#!/usr/bin/env bash
set -euo pipefail

MODEL_PATH="${MODEL_PATH:-/home/raqn/Downloads/Qwen4-35B-A3B-UD-IQ2_XS-00001-of-00002.gguf}"
HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8080}"

CTX_SIZE="${CTX_SIZE:-131072}"
THREADS="${THREADS:-10}"
BATCH_SIZE="${BATCH_SIZE:-512}"
UBATCH_SIZE="${UBATCH_SIZE:-256}"

# Giữ mức an toàn để tránh cudaMalloc OOM trên 4 GiB VRAM
N_CPU_MOE="${N_CPU_MOE:-48}"

# Mức hợp lý cho 4 GiB VRAM: q4_0 cho cả K & V (hoặc đổi CACHE_K=q8_0 nếu còn dư)
CACHE_K="${CACHE_K:-q4_0}"
CACHE_V="${CACHE_V:-q4_0}"

LOAD_MODE="${LOAD_MODE:-none}"

exec llama-server \
  -m "${MODEL_PATH}" \
  --host "${HOST}" \
  --port "${PORT}" \
  -c "${CTX_SIZE}" \
  -t "${THREADS}" \
  -b "${BATCH_SIZE}" \
  -ub "${UBATCH_SIZE}" \
  -ngl 99 \
  --n-cpu-moe "${N_CPU_MOE}" \
  --cache-type-k "${CACHE_K}" \
  --cache-type-v "${CACHE_V}" \
  --load-mode "${LOAD_MODE}" \
  -fa on \
  --jinja
