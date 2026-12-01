"""Multi-Agent Career Planning and Guidance System using Google ADK."""

from typing import Any, Dict, List
from dotenv import load_dotenv
from tools import analyze_skill_gap, format_career_plan, generate_learning_milestones

load_dotenv()

try:
    from google.adk.agents import Agent, SequentialAgent

    ADK_AVAILABLE = True
except ImportError:
    ADK_AVAILABLE = False


def build_career_guidance_pipeline():
    """Construct a sequential multi-agent pipeline for career planning."""
    if not ADK_AVAILABLE:
        raise ImportError(
            "google-adk is not installed. Install it with: pip install google-adk"
        )

    profile_agent = Agent(
        name="profile_analyzer_agent",
        model="gemini-2.5-flash",
        description="Extracts structured skills, education, and target role from user background.",
        instruction=(
            "Analyze the user background and return a concise JSON summary containing "
            "current_skills, academic_focus, and target_role."
        ),
    )

    gap_agent = Agent(
        name="skill_gap_agent",
        model="gemini-2.5-flash",
        description="Identifies missing technical and research skills for the target role.",
        instruction=(
            "Use the analyze_skill_gap tool to compare current skills against target role "
            "requirements and prioritize the top gaps."
        ),
        tools=[analyze_skill_gap],
    )

    roadmap_agent = Agent(
        name="roadmap_planner_agent",
        model="gemini-2.5-flash",
        description="Generates an actionable week-by-week project and study roadmap.",
        instruction=(
            "Use the generate_learning_milestones tool to build a structured 8-week "
            "career preparation plan with concrete deliverables."
        ),
        tools=[generate_learning_milestones],
    )

    return SequentialAgent(
        name="career_guidance_coordinator",
        sub_agents=[profile_agent, gap_agent, roadmap_agent],
    )


def run_local_demo(
    current_skills: List[str], target_role: str, weeks: int = 8
) -> Dict[str, Any]:
    """Run the core tool logic locally without requiring live API credentials."""
    return format_career_plan(
        current_skills=current_skills, target_role=target_role, weeks=weeks
    )
