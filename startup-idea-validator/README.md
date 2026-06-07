# Startup Idea Validator

An AI-powered multi-agent pipeline that evaluates startup ideas across three dimensions — market size, competitive landscape, and technical feasibility — then scores and delivers a final verdict.

## How It Works

The pipeline runs as a sequential flow of three stages:

```
User Input
    └── ParallelStartupResearch
    │       ├── Market Size Agent       → estimates market opportunity
    │       ├── Competitor Scan Agent   → identifies existing competition
    │       └── Tech Feasibility Agent  → assesses technical complexity
    └── Scoring Agent                  → produces numerical scores per dimension
    └── Decision Agent                 → issues final verdict (Strong / Neutral / Weak)
```

Built with [Google ADK](https://google.github.io/adk-docs/) using `SequentialAgent` and `ParallelAgent` primitives.

## Prerequisites

- Python 3.10+
- A Google AI API key (Gemini)

## Setup

1. Clone the repo and create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

```bash
cp .env.example .env
```

Then edit `.env` and fill in your values:

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Your Google AI (Gemini) API key |
| `MODEL` | Model to use (default: `gemini-2.0-flash`) |
| `GOOGLE_GENAI_USE_VERTEXAI` | Set to `true` if using Vertex AI, otherwise `false` |

## Running

Start the ADK web interface:

```bash
adk web
```

Then open the browser UI and describe your startup idea in the chat to receive a structured evaluation.

## Project Structure

```
startup_idea_validation_pipeline/
├── agent.py                          # Root SequentialAgent entry point
├── parallel_analysis/
│   ├── agent.py                      # ParallelAgent grouping the three research agents
│   ├── market_size_agent/            # Estimates total addressable market
│   ├── competitor_scan_agent/        # Identifies direct and indirect competitors
│   └── tech_feasibility_agent/       # Assesses build complexity and technical risk
├── scoring_agent/                    # Converts research output to numerical scores
└── decision_agent/                   # Issues final verdict based on scores
```
