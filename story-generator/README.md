# Story Generator

An AI-powered story generation pipeline built with [Google ADK](https://google.github.io/adk-docs/). Given a user prompt, it runs a sequential multi-agent pipeline that builds a world, designs a plot, creates characters, writes a draft, and polishes the final story.

## Pipeline

```
User Prompt
    │
    ▼
WorldBuilderAgent      – creates a detailed fictional world
    │
    ▼
PlotDesignerAgent      – designs the story plot
    │
    ▼
CharacterBuilderAgent  – creates the characters
    │
    ▼
StoryWriterAgent       – writes the story draft
    │
    ▼
EditorAgent            – polishes the final story
```

## Requirements

- Python 3.10+
- A Google AI Studio API key (or Vertex AI credentials)

## Setup

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Configure environment**

```bash
cp .env.example .env
```

Edit `.env` and fill in your values:

| Variable | Description |
|---|---|
| `MODEL` | Gemini model to use (e.g. `gemini-2.0-flash`) |
| `GOOGLE_API_KEY` | Your Google AI Studio API key |
| `GOOGLE_GENAI_USE_VERTEXAI` | Set to `true` to use Vertex AI instead of AI Studio |

## Run

```bash
adk web
```

This starts the ADK web UI where you can enter a story prompt and watch the pipeline generate your story step by step.
