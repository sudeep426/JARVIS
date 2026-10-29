# JARVIS

JARVIS is a desktop AI assistant inspired by the idea of a personal assistant with a wake word like "Hey JARVIS".

This project includes:
- PySide6 desktop app UI
- microphone input
- wake word listener
- AI responses using OpenAI
- text-to-speech output

## Features
- Say "Hey JARVIS" to activate the assistant
- Ask questions and commands naturally
- AI-generated answers using GPT
- Desktop window for a futuristic interface

## Setup

1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Set your API key

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key.

## Run

```bash
python desktop_app.py
```

## Usage

Say:
- "Hey JARVIS"
- then ask something like:
  - "What is the weather?"
  - "Open the browser"
  - "Write a Python script"
  - "Summarize this project"

## Notes
This is a starter desktop version of JARVIS. It uses a simple wake-word detection approach and can be upgraded with true hotword engines such as Porcupine or openWakeWord for a more production-grade experience.
