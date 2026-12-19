import json
import logging
import os
import sys
import time
import uuid
from flask import Flask, Response, jsonify, request
import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(line_buffering=True)

LOG_FILE = os.environ.get("PROXY_LOG_FILE", "")
handlers = [logging.StreamHandler(sys.stdout)]
if LOG_FILE:
    handlers.append(logging.FileHandler(LOG_FILE, encoding="utf-8"))

logging.basicConfig(
    level=os.environ.get("PROXY_LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
    handlers=handlers,
    force=True,
)
logger = logging.getLogger("anthropic_proxy")

app = Flask(__name__)
logging.getLogger("werkzeug").setLevel(logging.WARNING)

@app.before_request
def _log_incoming():
    logger.info("INCOMING %s %s", request.method, request.path)

LLAMA_URL = os.environ.get("LLAMA_URL", "http://127.0.0.1:8080/v1").rstrip("/")
LLAMA_MODEL = os.environ.get("LLAMA_MODEL", "qwen")
PROXY_HOST = os.environ.get("PROXY_HOST", "127.0.0.1")
PROXY_PORT = int(os.environ.get("PROXY_PORT", "8081"))
REQUEST_TIMEOUT = float(os.environ.get("REQUEST_TIMEOUT", "300"))


def _sanitize_tool_refs(obj, req_id, path="root", stats=None):
    if stats is None:
        stats = {"stripped": 0, "types": set()}

    if isinstance(obj, list):
        cleaned = []
        for idx, item in enumerate(obj):
            if isinstance(item, dict) and item.get("type") == "tool_reference":
                name = item.get("tool_name") or item.get("name") or "tool"
                stats["stripped"] += 1
                logger.warning(
                    "[%s] stripped tool_reference at %s[%d] (name=%s)",
                    req_id,
                    path,
                    idx,
                    name,
                )
                cleaned.append({"type": "text", "text": f"[tool_reference:{name}]"})
            else:
                cleaned.append(_sanitize_tool_refs(item, req_id, f"{path}[{idx}]", stats))
        return cleaned

    if isinstance(obj, dict):
        ptype = obj.get("type")
        if isinstance(ptype, str):
            stats["types"].add(ptype)
        return {k: _sanitize_tool_refs(v, req_id, f"{path}.{k}", stats) for k, v in obj.items()}

    return obj


def _extract_system_text(system_field):
    if isinstance(system_field, str):
        return system_field
    if isinstance(system_field, list):
        parts = []
        for item in system_field:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict) and item.get("type") == "text":
                parts.append(item.get("text", ""))
        return "\n".join(p for p in parts if p)
    return ""


def _normalize_content_list(content):
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""

    out = []
    for part in content:
        if isinstance(part, str):
            out.append({"type": "text", "text": part})
            continue
        if not isinstance(part, dict):
            continue

        ptype = part.get("type")
        if ptype == "text":
            out.append({"type": "text", "text": part.get("text", "")})
        elif ptype == "tool_reference":
            name = part.get("tool_name") or part.get("name") or "tool"
            out.append({"type": "text", "text": f"[tool_reference: {name}]"})
        elif ptype == "image":
            source = part.get("source", {})
            if source.get("type") == "url" and source.get("url"):
                out.append({"type": "image_url", "image_url": {"url": source["url"]}})
            elif source.get("type") == "base64" and source.get("data"):
                media_type = source.get("media_type", "image/png")
                data_url = f"data:{media_type};base64,{source['data']}"
                out.append({"type": "image_url", "image_url": {"url": data_url}})
        elif ptype == "image_url":
            out.append(part)
    return out


def _convert_messages(anthropic_messages, system_field):
    openai_messages = []

    system_text = _extract_system_text(system_field)
    if system_text:
        openai_messages.append({"role": "system", "content": system_text})

    for msg in anthropic_messages or []:
        role = msg.get("role", "user")
        content = msg.get("content", "")

        if isinstance(content, list):
            tool_calls = []
            tool_results = []
            other_parts = []

            for part in content:
                if not isinstance(part, dict):
                    continue
                ptype = part.get("type")
                if ptype == "tool_use":
                    tool_calls.append({
                        "id": part.get("id") or f"call_{uuid.uuid4().hex[:8]}",
                        "type": "function",
                        "function": {
                            "name": part.get("name", ""),
                            "arguments": json.dumps(part.get("input", {}), ensure_ascii=False),
                        },
                    })
                elif ptype == "tool_result":
                    res_content = part.get("content", "")
                    if isinstance(res_content, list):
                        res_content = json.dumps(
                            _normalize_content_list(res_content), ensure_ascii=False
                        )
                    elif not isinstance(res_content, str):
                        res_content = json.dumps(res_content, ensure_ascii=False)
                    tool_results.append({
                        "role": "tool",
                        "tool_call_id": part.get("tool_use_id", ""),
                        "content": res_content,
                    })
                else:
                    other_parts.append(part)

            if role == "assistant" and tool_calls:
                openai_messages.append({
                    "role": "assistant",
                    "content": _normalize_content_list(other_parts) if other_parts else None,
                    "tool_calls": tool_calls,
                })
            elif other_parts:
                openai_messages.append({
                    "role": role,
                    "content": _normalize_content_list(other_parts),
                })

            openai_messages.extend(tool_results)
        else:
            openai_messages.append({
                "role": role,
                "content": _normalize_content_list(content),
            })

    return openai_messages


def _convert_tools(anthropic_tools):
    if not anthropic_tools:
        return None
    converted = []
    for tool in anthropic_tools:
        if not isinstance(tool, dict):
            continue
        name = tool.get("name")
        if not name:
            continue
        converted.append({
            "type": "function",
            "function": {
                "name": name,
                "description": tool.get("description", ""),
                "parameters": tool.get("input_schema", {"type": "object", "properties": {}}),
            },
        })
    return converted or None


def _estimate_tokens(text):
    if not text:
        return 0
    return max(1, len(text) // 4)


def _openai_to_anthropic_response(data, requested_model):
    choice = (data.get("choices") or [{}])[0]
    message = choice.get("message") or {}
    finish_reason = choice.get("finish_reason") or "stop"

    content_blocks = []
    text = message.get("content")
    if isinstance(text, str) and text:
        content_blocks.append({"type": "text", "text": text})

    for tc in message.get("tool_calls") or []:
        fn = tc.get("function") or {}
        raw_args = fn.get("arguments") or "{}"
        try:
            parsed_args = json.loads(raw_args)
        except Exception:
            parsed_args = {"_raw": raw_args}
        content_blocks.append({
            "type": "tool_use",
            "id": tc.get("id") or f"call_{uuid.uuid4().hex[:8]}",
            "name": fn.get("name", ""),
            "input": parsed_args,
        })

    stop_reason_map = {
        "stop": "end_turn",
        "length": "max_tokens",
        "tool_calls": "tool_use",
    }
    stop_reason = stop_reason_map.get(finish_reason, "end_turn")

    usage = data.get("usage") or {}
    input_tokens = usage.get("prompt_tokens") or _estimate_tokens(json.dumps(data, ensure_ascii=False))
    output_tokens = usage.get("completion_tokens") or _estimate_tokens(text or "")

    return {
        "id": f"msg_{uuid.uuid4().hex[:24]}",
        "type": "message",
        "role": "assistant",
        "model": requested_model,
        "content": content_blocks,
        "stop_reason": stop_reason,
        "stop_sequence": None,
        "usage": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
        },
    }


def _sse_event(event_name, payload):
    return f"event: {event_name}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n"


@app.route("/health", methods=["GET"])
def health():
    logger.info("GET /health")
    return jsonify({"status": "ok", "llama_url": LLAMA_URL, "model": LLAMA_MODEL})


@app.route("/v1/messages", methods=["POST"])
def messages():
    req_id = uuid.uuid4().hex[:8]
    t0 = time.monotonic()

    body = request.get_json(silent=True) or {}
    requested_model = body.get("model") or LLAMA_MODEL
    stream = bool(body.get("stream", False))

    stats = {"stripped": 0, "types": set()}
    clean_messages = _sanitize_tool_refs(body.get("messages"), req_id, "messages", stats)
    clean_system = _sanitize_tool_refs(body.get("system"), req_id, "system", stats)

    converted_messages = _convert_messages(clean_messages, clean_system)
    converted_messages = _sanitize_tool_refs(converted_messages, req_id, "openai_messages", stats)

    payload = {
        "model": LLAMA_MODEL,
        "messages": converted_messages,
        "stream": stream,
    }

    if body.get("max_tokens") is not None:
        payload["max_tokens"] = body["max_tokens"]
    if body.get("temperature") is not None:
        payload["temperature"] = body["temperature"]
    if body.get("top_p") is not None:
        payload["top_p"] = body["top_p"]
    if body.get("stop_sequences"):
        payload["stop"] = body["stop_sequences"]

    tools = _convert_tools(body.get("tools"))
    if tools:
        payload["tools"] = tools

    logger.info(
        "[%s] POST /v1/messages model=%s stream=%s msgs=%d tools=%d stripped_refs=%d types=%s",
        req_id,
        requested_model,
        stream,
        len(converted_messages),
        len(tools or []),
        stats["stripped"],
        sorted(stats["types"]),
    )

    target_url = f"{LLAMA_URL}/chat/completions"

    try:
        upstream = requests.post(
            target_url,
            json=payload,
            stream=stream,
            timeout=REQUEST_TIMEOUT,
        )
    except requests.RequestException as exc:
        dt = time.monotonic() - t0
        logger.error("[%s] upstream request failed after %.2fs: %s", req_id, dt, exc)
        return jsonify({
            "type": "error",
            "error": {"type": "api_error", "message": f"Upstream request failed: {exc}"},
        }), 502

    if upstream.status_code >= 400:
        err_text = upstream.text
        dt = time.monotonic() - t0
        logger.error(
            "[%s] llama-server HTTP %d after %.2fs: %s",
            req_id,
            upstream.status_code,
            dt,
            err_text[:1000],
        )
        upstream.close()
        return jsonify({
            "type": "error",
            "error": {
                "type": "api_error",
                "message": f"llama-server error {upstream.status_code}: {err_text}",
            },
        }), upstream.status_code

    if not stream:
        data = upstream.json()
        dt = time.monotonic() - t0
        logger.info("[%s] 200 (non-stream) in %.2fs", req_id, dt)
        return jsonify(_openai_to_anthropic_response(data, requested_model))

    def generate():
        msg_id = f"msg_{uuid.uuid4().hex[:24]}"
        input_est = _estimate_tokens(json.dumps(payload["messages"], ensure_ascii=False))
        output_est = 0
        block_index = 0
        text_block_started = False
        tool_blocks = {}
        final_stop_reason = "end_turn"
        chunks_count = 0

        yield _sse_event("message_start", {
            "type": "message_start",
            "message": {
                "id": msg_id,
                "type": "message",
                "role": "assistant",
                "model": requested_model,
                "content": [],
                "stop_reason": None,
                "stop_sequence": None,
                "usage": {"input_tokens": input_est, "output_tokens": 0},
            },
        })

        try:
            for raw_line in upstream.iter_lines(decode_unicode=True):
                if not raw_line:
                    continue
                raw_data = raw_line[6:].strip() if raw_line.startswith("data: ") else raw_line.strip()
                if raw_data == "[DONE]":
                    break

                try:
                    chunk = json.loads(raw_data)
                except Exception:
                    continue

                chunks_count += 1
                choice = (chunk.get("choices") or [{}])[0]
                delta = choice.get("delta") or {}
                finish_reason = choice.get("finish_reason")

                content_delta = delta.get("content")
                if isinstance(content_delta, str) and content_delta:
                    if not text_block_started:
                        yield _sse_event("content_block_start", {
                            "type": "content_block_start",
                            "index": block_index,
                            "content_block": {"type": "text", "text": ""},
                        })
                        text_block_started = True
                    output_est += _estimate_tokens(content_delta)
                    yield _sse_event("content_block_delta", {
                        "type": "content_block_delta",
                        "index": block_index,
                        "delta": {"type": "text_delta", "text": content_delta},
                    })

                for tc_delta in delta.get("tool_calls") or []:
                    tc_idx = tc_delta.get("index", 0)
                    fn_delta = tc_delta.get("function") or {}

                    if tc_idx not in tool_blocks:
                        if text_block_started:
                            yield _sse_event("content_block_stop", {
                                "type": "content_block_stop",
                                "index": block_index,
                            })
                            block_index += 1
                            text_block_started = False

                        call_id = tc_delta.get("id") or f"call_{uuid.uuid4().hex[:8]}"
                        call_name = fn_delta.get("name") or ""
                        current_idx = block_index
                        block_index += 1
                        tool_blocks[tc_idx] = {
                            "block_index": current_idx,
                            "id": call_id,
                            "name": call_name,
                            "args": "",
                        }
                        yield _sse_event("content_block_start", {
                            "type": "content_block_start",
                            "index": current_idx,
                            "content_block": {
                                "type": "tool_use",
                                "id": call_id,
                                "name": call_name,
                                "input": {},
                            },
                        })

                    entry = tool_blocks[tc_idx]
                    if fn_delta.get("name") and not entry["name"]:
                        entry["name"] = fn_delta["name"]
                    arg_chunk = fn_delta.get("arguments")
                    if isinstance(arg_chunk, str) and arg_chunk:
                        entry["args"] += arg_chunk
                        output_est += _estimate_tokens(arg_chunk)
                        yield _sse_event("content_block_delta", {
                            "type": "content_block_delta",
                            "index": entry["block_index"],
                            "delta": {"type": "input_json_delta", "partial_json": arg_chunk},
                        })

                if finish_reason == "tool_calls" or tool_blocks:
                    final_stop_reason = "tool_use"
                elif finish_reason == "length":
                    final_stop_reason = "max_tokens"

        finally:
            upstream.close()
            dt = time.monotonic() - t0
            logger.info(
                "[%s] stream done in %.2fs chunks=%d stop=%s tools=%d",
                req_id,
                dt,
                chunks_count,
                final_stop_reason,
                len(tool_blocks),
            )

        if text_block_started:
            yield _sse_event("content_block_stop", {
                "type": "content_block_stop",
                "index": block_index,
            })

        for entry in sorted(tool_blocks.values(), key=lambda x: x["block_index"]):
            yield _sse_event("content_block_stop", {
                "type": "content_block_stop",
                "index": entry["block_index"],
            })

        yield _sse_event("message_delta", {
            "type": "message_delta",
            "delta": {"stop_reason": final_stop_reason, "stop_sequence": None},
            "usage": {"output_tokens": output_est},
        })
        yield _sse_event("message_stop", {"type": "message_stop"})

    return Response(generate(), mimetype="text/event-stream")


if __name__ == "__main__":
    logger.info(
        "Starting proxy on %s:%d -> %s (model=%s)",
        PROXY_HOST,
        PROXY_PORT,
        LLAMA_URL,
        LLAMA_MODEL,
    )
    app.run(host=PROXY_HOST, port=PROXY_PORT, threaded=True)
