# Math Problem Solver

A multi-agent math tutoring pipeline built with [Google ADK](https://google.github.io/adk-docs/). It deliberately generates an incorrect solution, then iteratively verifies and corrects it — demonstrating how `SequentialAgent`, `LoopAgent`, and `LlmAgent` compose in ADK.

## How It Works

```
User Input
    │
    ▼
┌─────────────────────────────────────────────────────┐
│ MathSolverPipeline  (SequentialAgent)               │
│                                                     │
│  1. ReasonerAgent  ──► produces a flawed attempt    │
│                                                     │
│  2. MathRefinementLoop  (LoopAgent, max 5 iters)    │
│      ├── VerifierAgent  ──► grades the attempt      │
│      └── FixerAgent    ──► fixes one error at a     │
│                            time; exits when correct  │
└─────────────────────────────────────────────────────┘
```

| Agent | Role |
|---|---|
| **ReasonerAgent** | Acts as a mistake-prone 5th grader — intentionally produces a wrong solution |
| **VerifierAgent** | Strict teacher; checks the attempt against its own correct solution and returns `CORRECT` or `NOT CORRECT` |
| **FixerAgent** | Patient tutor; fixes exactly one error per iteration; calls `exit_loop` when the verdict is `CORRECT` |

## Project Structure

```
math-problem-solver/
├── math_solver_pipeline/
│   ├── agent.py                    # Root SequentialAgent
│   ├── reasoner_agent/
│   │   ├── agent.py
│   │   └── prompt.py
│   └── math_loop/
│       ├── agent.py                # LoopAgent (max 5 iterations)
│       ├── verifier_agent/
│       │   ├── agent.py
│       │   └── prompt.py
│       └── fixer_agent/
│           ├── agent.py
│           ├── prompt.py
│           └── tool.py             # exit_loop tool
├── .env.example
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10+
- A Google AI API key (get one at [aistudio.google.com](https://aistudio.google.com))

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Copy the environment file and fill in your values:
```bash
cp .env.example .env
```

Edit `.env`:
```env
MODEL=gemini-2.0-flash
GOOGLE_API_KEY=your_api_key_here
GOOGLE_GENAI_USE_VERTEXAI=false
```

## Run

```bash
adk web --port 8001
```

Then open [http://localhost:8001](http://localhost:8001) in your browser and type any math problem to watch the pipeline reason, verify, and self-correct in real time.
