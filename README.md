# Multi-Agent Career Planning & Guidance System

A modular multi-agent AI system built with the **Google Agent Development Kit (ADK)** to orchestrate structured reasoning across specialized agents and generate personalized career and academic recommendations.

## Core Architecture

```text
User Input (Skills, Background, Target Role)
    |
    v
Orchestrator Agent (Google ADK SequentialAgent)
    |-- 1. Profile Analyzer Agent (extracts structured context)
    |-- 2. Skill-Gap Analysis Agent (calls analyze_skill_gap)
    '-- 3. Roadmap Planner Agent (calls generate_learning_milestones)
    |
    v
Structured Career & Academic Recommendations
```

## Key Components
* **Multi-Agent Orchestration (`agent.py`):** Coordinates specialized ADK agents (`profile_analyzer_agent`, `skill_gap_agent`, `roadmap_planner_agent`) using `SequentialAgent`.
* **Structured Reasoning Tools (`tools.py`):** Implements deterministic skill-gap analysis (`analyze_skill_gap`) and milestone synthesis (`generate_learning_milestones`) with input validation.
* **Reproducible Local CLI (`main.py`):** Runs the full pipeline locally without requiring live API credentials.
* **Automated Tests (`tests/test_career_guidance.py`):** Verifies skill matching, fallback handling, milestone distribution, and CLI JSON output with `pytest`.

## Tech Stack
* Python, Google Agent Development Kit (ADK), Pydantic, python-dotenv, pytest

## Setup & Usage
```bash
git clone https://github.com/10xonkar/adk-multi-agent-career-guidance.git
cd adk-multi-agent-career-guidance
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the local demo:
```bash
python main.py --skills Python scikit-learn SQL Git --role "Student Researcher (AI/ML)"
```

Run the test suite:
```bash
pytest -v
```

### Sample Input & Output
```text
$ python main.py --skills Python scikit-learn SQL Git --role "Student Researcher (AI/ML)"
Target Role: Student Researcher (AI/ML)
ADK Runtime Available: False
Matched Skills (42.9%): Python, SQL, Git
Missing Skills: Machine Learning, Deep Learning, Data Science, Research Paper Implementation

Generated Roadmap:
  Week 1: Machine Learning -> Build and document a reproducible mini-project demonstrating Machine Learning.
  Week 2: Deep Learning -> Build and document a reproducible mini-project demonstrating Deep Learning.
  Week 3: Data Science -> Build and document a reproducible mini-project demonstrating Data Science.
  Week 4: Research Paper Implementation -> Build and document a reproducible mini-project demonstrating Research Paper Implementation.
```

*(Optional) To run with live Google ADK agents on Python 3.10+, install `google-adk>=0.1.0` and add `GOOGLE_API_KEY=your_api_key_here` to `.env`.*
