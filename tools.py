"""Tool functions used by the ADK Career Planning and Guidance agents."""

from typing import Any, Dict, List

ROLE_BENCHMARKS: Dict[str, List[str]] = {
    "AI/ML Research Intern": [
        "Python",
        "PyTorch",
        "Machine Learning",
        "Deep Learning",
        "Experiment Tracking",
        "Research Paper Implementation",
        "Git",
    ],
    "Student Researcher (AI/ML)": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Data Science",
        "SQL",
        "Git",
        "Research Paper Implementation",
    ],
    "Software Engineering Intern": [
        "Python",
        "Data Structures",
        "Algorithms",
        "System Design",
        "SQL",
        "Git",
        "Testing",
    ],
}

DEFAULT_ROLE = "AI/ML Research Intern"


def analyze_skill_gap(current_skills: List[str], target_role: str) -> Dict[str, Any]:
    """Compare current user skills against benchmark skills for a target role.

    Args:
        current_skills: List of skill names the user currently has.
        target_role: Target role key from ROLE_BENCHMARKS.

    Returns:
        Dictionary containing matched skills, missing skills, coverage percentage,
        and whether the requested role matched a known benchmark.
    """
    if not isinstance(current_skills, list):
        raise ValueError("current_skills must be a list of strings.")

    normalized_current = {
        skill.strip().lower()
        for skill in current_skills
        if isinstance(skill, str) and skill.strip()
    }
    role_key = target_role.strip() if isinstance(target_role, str) else ""
    benchmark_found = role_key in ROLE_BENCHMARKS
    resolved_role = role_key if benchmark_found else DEFAULT_ROLE
    required = ROLE_BENCHMARKS[resolved_role]

    matched = [skill for skill in required if skill.lower() in normalized_current]
    missing = [skill for skill in required if skill.lower() not in normalized_current]

    coverage = round((len(matched) / len(required)) * 100, 1) if required else 0.0
    return {
        "requested_role": role_key or DEFAULT_ROLE,
        "resolved_role": resolved_role,
        "benchmark_found": benchmark_found,
        "matched_skills": matched,
        "missing_skills": missing,
        "coverage_percent": coverage,
    }


def generate_learning_milestones(
    missing_skills: List[str], weeks: int = 8
) -> List[Dict[str, Any]]:
    """Distribute missing skills across a structured multi-week milestone plan.

    Args:
        missing_skills: List of skills the user needs to acquire.
        weeks: Number of weeks in the study plan (must be >= 1).

    Returns:
        List of weekly milestone dictionaries sorted by week number.
    """
    if weeks < 1:
        raise ValueError("weeks must be at least 1.")

    cleaned_skills = [
        skill.strip()
        for skill in missing_skills
        if isinstance(skill, str) and skill.strip()
    ]
    if not cleaned_skills:
        return [
            {
                "week": 1,
                "focus": "Portfolio polish and mock interviews",
                "deliverable": "Finalize project documentation and run timed technical interviews.",
            }
        ]

    milestones = []
    for idx, skill in enumerate(cleaned_skills):
        week_num = (idx % weeks) + 1
        milestones.append(
            {
                "week": week_num,
                "focus": skill,
                "deliverable": (
                    f"Build and document a reproducible mini-project demonstrating {skill}."
                ),
            }
        )

    milestones.sort(key=lambda item: item["week"])
    return milestones


def format_career_plan(
    current_skills: List[str], target_role: str, weeks: int = 8
) -> Dict[str, Any]:
    """Run the full deterministic skill-gap and milestone synthesis pipeline."""
    gaps = analyze_skill_gap(current_skills=current_skills, target_role=target_role)
    roadmap = generate_learning_milestones(
        missing_skills=gaps["missing_skills"], weeks=weeks
    )
    return {
        "target_role": gaps["resolved_role"],
        "skill_gap_analysis": gaps,
        "roadmap": roadmap,
    }
