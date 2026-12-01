# Multi-Agent Career Planning & Guidance System

A modular multi-agent AI system built with the **Google Agent Development Kit (ADK)** to orchestrate structured reasoning and generate personalized career and academic recommendations.

## Core Architecture

```text
User Input
    │
    ▼
Orchestrator Agent (Google ADK)
    ├── Profile & Context Agent
    ├── Skill-Gap Analysis Agent
    └── Roadmap Synthesis Agent
    │
    ▼
Structured Recommendations
```

## Key Components
* **Multi-Agent Orchestration:** Coordinates specialized agents using Google ADK for modular task execution.
* **Structured Reasoning Pipeline:** Separates user context parsing from recommendation synthesis.
* **Extensible Tooling:** Supports adding domain-specific agents and evaluation rubrics.

## Tech Stack
* Python, Google Agent Development Kit (ADK), `pandas`, `scikit-learn`

## Setup & Usage
```bash
git clone https://github.com/10xonkar/adk-multi-agent-career-guidance.git
cd adk-multi-agent-career-guidance
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Add your API key to `.env`:
```env
GOOGLE_API_KEY=your_api_key_here
```

Run the application:
```bash
python main.py
```