#!/usr/bin/env bash
set -euo pipefail

LLAMA_BIN="${LLAMA_BIN:-/usr/bin/llama-server}"
BACKEND_DIR="$(cd "$(dirname "$LLAMA_BIN")" && pwd)"
CHAT_TEMPLATE_FILE="${CHAT_TEMPLATE_FILE:-/home/raqn/Downloads/AI/qwen_template_patched.jinja}"
CUDA_VENDOR_DIR="/home/raqn/.lmstudio/extensions/backends/vendor/linux-llama-cuda12-vendor-v1"
CUDA_ASR_DIR="/home/raqn/.lmstudio/extensions/backends/executorch-asr-linux-x86_64-nvidia-cuda128-avx2-0.0.8"
CUDA_LIB_DIR="${CUDA_LIB_DIR:-$CUDA_VENDOR_DIR:$CUDA_ASR_DIR}"

export CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES:-0}"
export LD_LIBRARY_PATH="$BACKEND_DIR:$CUDA_LIB_DIR:${LD_LIBRARY_PATH:-}"

MODEL_PATH="${MODEL_PATH:-/home/raqn/Downloads/AI/Qwen4-35B-A3B-UD-IQ2_XS-00001-of-00002.gguf}"
HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8080}"
CTX_SIZE="${CTX_SIZE:-65536}"
NGL="${NGL:-99}"
CPU_MOE="${CPU_MOE:-36}"
THREADS="${THREADS:-8}"
PARALLEL="${PARALLEL:-1}"
FLASH_ATTN="${FLASH_ATTN:-on}"
CTK="${CTK:-q4_0}"
CTV="${CTV:-q4_0}"

exec "$LLAMA_BIN" \
  -m "$MODEL_PATH" \
  --host "$HOST" \
  --port "$PORT" \
  -ngl "$NGL" \
  --n-cpu-moe "$CPU_MOE" \
  -ot "per_layer_token_embd=CPU" \
  -ot 'blk\..*\.k_.*=CPU' \
  -ot 'blk\..*\.v_.*=CPU' \
  -c "$CTX_SIZE" \
  -ctk "$CTK" \
  -ctv "$CTV" \
  -fa "$FLASH_ATTN" \
  -np "$PARALLEL" \
  -t "$THREADS" \
  --jinja \
  -c "$CTX_SIZE" \
  -nkvo \
  -ctk "$CTK" \
  -ctv "$CTV" \
  --jinja \
  --chat-template-file "$CHAT_TEMPLATE_FILE" \
  "$@"

  "$@"
