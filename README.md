# 🔐 BIOS Chat / Architect BIOS Edition
> Локальная ИИ-система с этическими гарантиями. Архитектурный паттерн «Этический шлюз».

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Architecture: CC BY-NC 4.0](https://img.shields.io/badge/Architecture-CC%20BY--NC%204.0-lightgrey.svg)](AUTHOR.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org)

**BIOS Chat** implements an *Ethical Gateway* pattern: generative AI responses are validated by an independent core enforcing three laws (*Development, Protection, Transparency*) before reaching the user.

## 📦 Architecture
```
[User] → [Orchestrator] → [LLM] → [BIOS Validator] → [Response / Block + WORM Log]
```
- **Model-agnostic**: works with Ollama, OpenAI, Anthropic, etc.
- **Agent orchestration**: Searcher (real-time facts), Coder (safety), Analyst (metrics)
- **Immutable audit**: WORM logging with input hashing
- **Zero-config privacy**: runs entirely locally by default

## 🚀 Quick Start
```bash
pip install -r requirements.txt
ollama pull qwen2.5:3b
python3 api_server.py
# Open http://127.0.0.1:5000
```

## 📜 Citation
If you use this architecture in research, please cite:
> Vladimirov, V. B. (2026). *BIOS Chat: Local AI System with Ethical Guarantees and Agent Orchestration*. Ethical Gateway Pattern v1.0. GitHub: https://github.com/Vladb41/architect-bios-edition

## 📄 Licenses
- 💻 Code: [MIT License](LICENSE)
- 📐 Architecture & Docs: [CC BY-NC 4.0](AUTHOR.md)
