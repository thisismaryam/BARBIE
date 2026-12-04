# BARBIE v0 — hello and to-dos, plus chat

BARBIE is a tiny command-line assistant. Run `friday.py`, tell it your name, and it greets you once, then listens for commands in a loop:

- `add <task>` — append a task
- `list` — show numbered tasks
- `done <number>` — mark a task done
- `chat <message>` — send a message to a free LLM and print the answer (remembers earlier turns while running)
- `quit` — exit

Unknown commands get a polite, literal answer — BARBIE does exactly what you say.

## Install

```bash
git clone https://github.com/thisismaryam/BARBIE.git
cd BARBIE
python -m pip install pytest
python -m pytest
python friday.py
```

BARBIE uses `FRIDAY_URL`, `FRIDAY_MODEL`, and (for a cloud model) `FRIDAY_API_KEY`
to connect to an OpenAI-compatible chat endpoint. For example, with Ollama running
locally in PowerShell:

```powershell
$env:FRIDAY_URL = "https://api.groq.com/openai/v1/chat/completions"
$env:FRIDAY_MODEL = "openai/gpt-oss-120b"
$env:FRIDAY_API_KEY = "paste-your-key-here"
python friday.py
python friday.py
```

In the terminal, use `add <task>`, `list`, `done <number>`, `chat <message>`,
and `quit`. Completing a task removes it from the active list.
