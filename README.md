# LLM Council – Modular Multi-LLM Reasoning System

A clean and minimal implementation of **Andrej Karpathy's LLM Council**, where multiple language models collaborate through independent opinions, peer review, and final synthesis by a chairman model.

# Overview

The LLM Council works in three stages:

1. **First Opinions** – Each LLM independently answers the user's question.  
2. **Peer Review** – Each LLM anonymously reviews all answers and provides critique.  
3. **Chairman Synthesis** – A selected chairman model combines everything into one final answer.

This architecture improves reasoning quality, reduces hallucinations, and creates a "committee of experts" effect.

# Project Structure

```
llm_council/
├── .env
├── requirements.txt
├── main.py
├── config/
│   └── settings.py
├── models/
│   └── llm_factory.py
├── prompts/
│   └── templates.py
├── council/
│   ├── first_opinion.py
│   ├── peer_review.py
│   └── synthesis.py
└── utils/
    └── helpers.py
```

# Installation

## Install dependencies

```bash
pip install -r requirements.txt
```

## Add API keys in .env

```ini
OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key
HF_TOKEN=your_huggingface_key
```

# Usage

## Run the council

```bash
python main.py
```

## Use programmatically

```python
from main import LLMCouncil

council = LLMCouncil()
response = council.run("Explain quantum entanglement.")
print(response["final_answer"])
```

# Configuration

Edit `config/settings.py` to change model behavior.

## Choose the chairman model

```python
CHAIRMAN = "openai_gpt"
# Options: openai_gpt, gemini_25_pro, groq_llama70b, qwen_72b
```

## Adjust generation settings

```python
TEMPERATURE = 0.7
MAX_NEW_TOKENS = 512
REPETITION_PENALTY = 1.05
```

## Add or remove model backends

```bash
models/llm_factory.py
```

# Inspiration

This project is inspired by **Andrej Karpathy's LLM Council** concept.

# License

MIT License - feel free to use and modify as needed.

# Contributing

Contributions are welcome! Please open an issue or submit a pull request.

# Contact

For questions or feedback, please open an issue on GitHub.