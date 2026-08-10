# Local AI Assistant

An experimental, modular Python project for running local language-model workflows with Hugging Face Transformers.

The repository explores a small assistant architecture with separate chat and translation modules, local model caching, and a simple command-line entry point.

## Current Scope

Implemented components include:

- local text-chat workflow
- Turkish to English translation
- English to Turkish translation
- Hugging Face model caching for offline reuse after initial download
- modular Python package structure
- environment-based configuration

Some folders in the repository are placeholders for future modules and are not presented as completed features.

## Tech Stack

- Python 3.10+
- Hugging Face Transformers
- PyTorch
- SentencePiece
- python-dotenv

## Models

The project is configured around the following models:

- `facebook/blenderbot-400M-distill` - text chat
- `Helsinki-NLP/opus-mt-tr-en` - Turkish to English translation
- `Helsinki-NLP/opus-mt-tc-big-en-tr` - English to Turkish translation

Models are stored outside Git tracking under the local cache directory.

## Project Structure

```text
ai_assistant/
├── core/
├── modules/
│   ├── text_chat/
│   ├── translator/
│   ├── summarizer/          # placeholder / future work
│   ├── sentiment_analyzer/  # placeholder / future work
│   └── image_captioner/     # placeholder / future work
├── data/
│   └── cache/
├── tests/
├── run.py
├── requirements.txt
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
```

The required Hugging Face models can be downloaded on first use or placed in the local cache directory in advance.

Run the CLI entry point with:

```bash
python run.py
```

## Status

This is a learning and architecture experiment rather than a production assistant. The current codebase focuses on local inference, translation, and modular organization.

Potential future work includes summarization, sentiment analysis, image captioning, stronger logging, and a web API.

## License

MIT License.
