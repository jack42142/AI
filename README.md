# Awesome Open Source Models (2026)

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Awesome](https://img.shields.io/badge/awesome-open--source--ai-ff69b4.svg) ![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

A curated list of notable open-source AI models across various domains—from coding and cybersecurity to video generation and speech recognition—linking directly to their official Hugging Face repositories.

---

## Table of Contents

* [1. Coding](#1-coding)
* [2. General Chat](#2-general-chat)
* [3. Cybersecurity](#3-cybersecurity)
* [4. Uncensored](#4-uncensored)
* [5. Computer Vision](#5-computer-vision)
* [6. Video Generation](#6-video-generation)
* [7. File Search (RAG & Retrieval)](#7-file-search-rag--retrieval)
* [8. Speech to Text (ASR)](#8-speech-to-text-asr)
* [Quick Start](#quick-start)
* [Disclaimer](#disclaimer)

---

## 1. Coding

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Ornith 1.5** | Specialized MoE model family built for coding agents and end-to-end self-improvement. | [ornith-ai/Ornith-1.5-122B](https://huggingface.co/ornith-ai/Ornith-1.5-122B) · [Collection](https://huggingface.co/collections/ornith-ai/ornith-15) |
| **SelfForge 35B** | Built on Qwen4-35B-A3B, optimized for local coding with `llama.cpp` GGUF and MLX support. | [joshuaswarren/SelfForge-35B](https://huggingface.co/joshuaswarren/SelfForge-35B) |
| **Qwen4 35B** | 4th-generation multimodal MoE model (35B total, 3B active) with a 1M context window. | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |

## 2. General Chat

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Nemotron 3 Super** | NVIDIA Mamba2-Transformer hybrid LatentMoE model (120B total, 12B active) for agents & chat. | [nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16) |
| **Hydra 1 Flash** | Perplexity's multi-agent RL-tuned model for deep research, search, and general reasoning. | [perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash) |
| **Mistral 5 Nano** | Mistral & NVIDIA co-trained MoE model (95.2B total, 6.7B active) with 1M context window. | [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |

## 3. Cybersecurity

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Mistral 5 Flash** | Larger Mistral 5 MoE (422.1B total, 24.1B active) strong in agentic coding and cyber tasks. | [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) |
| **Mistral 5 Nano** | Compact Mistral 5 variant with strong performance on cyber benchmarks. | [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| **DeepSeek V4.1** | DeepSeek V4 family reasoning models suited for vulnerability and malware analysis. | [DeepSeek-V4 Collection](https://huggingface.co/collections/deepseek-ai/deepseek-v4) |
| **Foundation-Sec** | Cisco Foundation AI's open model built specifically for cybersecurity workflows (Llama 3.1 8B base). | [fdtn-ai/Foundation-Sec-8B](https://huggingface.co/fdtn-ai/Foundation-Sec-8B) · [Instruct](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct) |

## 4. Uncensored

> **Note:** Community-modified (abliterated/uncensored) versions remove standard safety refusals. Use responsibly and in compliance with local laws.

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **DeepSeek V4.1** *(Modified)* | Community fine-tunes and abliterated builds based on DeepSeek V4/V4.1. | [Hugging Face Search](https://huggingface.co/models?search=deepseek+uncensored) |
| **Mistral 5 Nano** *(Modified)* | Uncensored community variants derived from Mistral 5 Nano (NemoChonk-Nano). | [Hugging Face Search](https://huggingface.co/models?search=nemochonk+uncensored) |

## 5. Computer Vision

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Qwen4 35B** | Multimodal MoE with native text, image, and video comprehension capabilities. | [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Mistral 5 Nano** | Supports text and image inputs for lightweight visual understanding tasks. | [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| **Ornith 1.5** | Integrated visual understanding capabilities for UI/UX and agentic workflows. | [ornith-ai/Ornith-1.5-122B](https://huggingface.co/ornith-ai/Ornith-1.5-122B) |

## 6. Video Generation

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **LTX 2.5** | Open-source video, audio, and world simulation model by Lightricks. | [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) |
| **Wan 2.2 · Image** | Image-to-Video (I2V) MoE generation model (14B active) from the Wan series. | [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) |
| **Wan 2.2 · Text** | Text-to-Video (T2V) MoE generation model (14B active) from the Wan series. | [Wan-AI/Wan2.2-T2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B) |
| **Wan 2.2 · TI2V-5B** | Hybrid Text+Image-to-Video 5B model (720p@24fps) with GGUF builds for ComfyUI. | [Wan-AI/Wan2.2-TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) · [GGUF](https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF) |

## 7. File Search (RAG & Retrieval)

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Qwen3 Embed** | Multilingual text embedding model series (0.6B / 4B / 8B) for semantic search & RAG. | [Qwen/Qwen3-Embedding-8B](https://huggingface.co/Qwen/Qwen3-Embedding-8B) |
| **Qwen3 Reranker** | Multilingual reranking model series (0.6B / 4B / 8B) to boost retrieval precision. | [Qwen/Qwen3-Reranker-0.6B](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) · [Collection](https://huggingface.co/collections/Qwen/qwen3-reranker) |

## 8. Speech to Text (ASR)

| Model | Description | Direct Link |
| :--- | :--- | :--- |
| **Canary-Qwen** | Hybrid ASR + LLM model combining NVIDIA FastConformer and Qwen. | [Hugging Face Blog & Guide](https://huggingface.co/blog/norwooodsystems/faster-whisper-vs-canary-qwen-2-5b) |
| **Parakeet CTC** | High-throughput, low-latency ASR model (0.6B) from NVIDIA NeMo. | [nvidia/parakeet-ctc-0.6b](https://huggingface.co/nvidia/parakeet-ctc-0.6b) · [Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese) |
| **Whisper v3** | Widely adopted open-source multilingual speech recognition model by OpenAI. | [openai/whisper-large-v3](https://huggingface.co/openai/whisper-large-v3) |

---

## Quick Start

Most LLM models listed above can be downloaded and run locally using standard open-source tools:

```bash
# Example using Hugging Face CLI
huggingface-cli download <org>/<model-name>

# Run GGUF LLM builds with llama.cpp
llama serve -hf joshuaswarren/SelfForge-35B:Q4_K_M

# Note: Video diffusion GGUFs (e.g. Wan2.2-TI2V-5B-GGUF) require ComfyUI + ComfyUI-GGUF, not llama.cpp
```

---

## Disclaimer

For community-modified uncensored variants, search links are provided so you can choose the latest abliterated build and quantization format (`GGUF`, `AWQ`, `FP8`, etc.) that best fits your hardware.