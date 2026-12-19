# Awesome Open Source Models (2026)

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Awesome](https://img.shields.io/badge/awesome-open--source--ai-ff69b4.svg) ![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

A curated list of notable open-source AI models across various domains—from coding and cybersecurity to video generation and speech recognition.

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

| Model | Description | Link |
| :--- | :--- | :--- |
| **Ornith 1.5** | Specialized model designed for coding assistance and code reasoning. | [Hugging Face](https://huggingface.co/models?search=ornith) |
| **SelfForge 35B** | Qwen/Alibaba ecosystem model optimized for self-improvement and code generation. | [Hugging Face](https://huggingface.co/models?search=SelfForge) |
| **Qwen4 35B** | 4th-generation Qwen model (Alibaba Cloud) with 35B parameters, excelling in programming tasks. | [Hugging Face](https://huggingface.co/Qwen) |

## 2. General Chat

| Model | Description | Link |
| :--- | :--- | :--- |
| **Nemotron 3 Super** | High-performance large language model developed by NVIDIA. | [Hugging Face](https://huggingface.co/nvidia) |
| **Hydra 1 Flash** | Latency-optimized model tailored for fast, general-purpose conversations. | [Hugging Face](https://huggingface.co/models?search=hydra) |
| **Mistral 5 Nano** | Lightweight, high-speed model from the Mistral 5 generation. | [Hugging Face](https://huggingface.co/mistralai) |

## 3. Cybersecurity

| Model | Description | Link |
| :--- | :--- | :--- |
| **Mistral 5 Flash** | Fast-inference model optimized for security analysis and threat detection. | [Hugging Face](https://huggingface.co/mistralai) |
| **Mistral 5 Nano** | Compact Mistral 5 variant ideal for running local security testing workflows. | [Hugging Face](https://huggingface.co/mistralai) |
| **DeepSeek V4.1** | Powerful reasoning model from DeepSeek suited for vulnerability and malware analysis. | [Hugging Face](https://huggingface.co/deepseek-ai) |
| **Foundation-Sec** | Purpose-built foundation model dedicated specifically to cybersecurity. | [Hugging Face](https://huggingface.co/models?search=Foundation-Sec) |

## 4. Uncensored

> **Note:** Community-modified (abliterated/uncensored) versions remove standard safety refusals. Use responsibly and in compliance with local laws.

| Model | Description | Link |
| :--- | :--- | :--- |
| **DeepSeek V4.1** *(Modified)* | Community fine-tunes and abliterated builds based on DeepSeek V4.1. | [Hugging Face](https://huggingface.co/models?search=deepseek+uncensored) |
| **Mistral 5 Nano** *(Modified)* | Uncensored community variants derived from Mistral 5 Nano. | [Hugging Face](https://huggingface.co/models?search=mistral+uncensored) |

## 5. Computer Vision

| Model | Description | Link |
| :--- | :--- | :--- |
| **Qwen4 35B** | Multimodal model with strong image and text comprehension capabilities. | [Hugging Face](https://huggingface.co/Qwen) |
| **Mistral 5 Nano** | Compact vision-language support for lightweight visual understanding tasks. | [Hugging Face](https://huggingface.co/mistralai) |
| **Ornith 1.5** | Integrated visual understanding capabilities, particularly useful for UI/UX analysis. | [Hugging Face](https://huggingface.co/models?search=ornith) |

## 6. Video Generation

| Model | Description | Link |
| :--- | :--- | :--- |
| **LTX 2.5** | Open-source video generation model developed by Lightricks. | [Hugging Face](https://huggingface.co/Lightricks) |
| **Wan 2.2 · Image** | Image-to-Video (I2V) generation model from the Wan series. | [Hugging Face](https://huggingface.co/Wan-AI) |
| **Wan 2.2 · Text** | Text-to-Video (T2V) generation model from the Wan series. | [Hugging Face](https://huggingface.co/Wan-AI) |

## 7. File Search (RAG & Retrieval)

| Model | Description | Link |
| :--- | :--- | :--- |
| **Qwen3 Embed** | High-quality text embedding model for semantic search and RAG pipelines. | [Hugging Face](https://huggingface.co/Qwen) |
| **Qwen3 Reranker** | Reranking model designed to boost retrieval precision and relevance. | [Hugging Face](https://huggingface.co/Qwen) |

## 8. Speech to Text (ASR)

| Model | Description | Link |
| :--- | :--- | :--- |
| **Canary-Qwen** | Hybrid Automatic Speech Recognition (ASR) model combining NVIDIA Canary and Qwen architectures. | [Hugging Face](https://huggingface.co/nvidia) |
| **Parakeet CTC** | High-throughput, low-latency ASR model from NVIDIA. | [Hugging Face](https://huggingface.co/models?search=nvidia/parakeet) |
| **Whisper v3** | Widely adopted open-source speech recognition model by OpenAI. | [Hugging Face](https://huggingface.co/openai/whisper-large-v3) |

---

## Quick Start

Most models listed above can be downloaded and run locally using standard open-source tools:

```bash
# Example using Hugging Face CLI
huggingface-cli download <org>/<model-name>

# Or run GGUF/quantized builds via Ollama / llama.cpp / vLLM
ollama run <model-name>
```

---

## Disclaimer

Some newer models or community-modified variants link directly to their respective Hugging Face organization pages or search queries so you can choose the exact quantization format (`GGUF`, `AWQ`, `FP8`, etc.) that best fits your hardware.