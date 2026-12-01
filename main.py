"""CLI entry point for the Multi-Agent Career Planning and Guidance System."""

import argparse
import json
from typing import List, Optional
from agent import ADK_AVAILABLE, run_local_demo


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """Parse command-line arguments for the career guidance CLI."""
    parser = argparse.ArgumentParser(
        description="Run the Multi-Agent Career Planning & Guidance System locally."
    )
    parser.add_argument(
        "--skills",
        nargs="+",
        default=["Python", "scikit-learn", "SQL", "Git"],
        help="List of current skills (space-separated).",
    )
    parser.add_argument(
        "--role",
        default="Student Researcher (AI/ML)",
        help="Target role (e.g., 'Student Researcher (AI/ML)', 'AI/ML Research Intern').",
    )
    parser.add_argument(
        "--weeks",
        type=int,
        default=8,
        help="Number of weeks for the generated learning roadmap.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the full output as formatted JSON.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    """Execute the local career guidance pipeline and display results."""
    args = parse_args(argv)
    result = run_local_demo(
        current_skills=args.skills,
        target_role=args.role,
        weeks=args.weeks,
    )

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    gaps = result["skill_gap_analysis"]
    print(f"Target Role: {result['target_role']}")
    print(f"ADK Runtime Available: {ADK_AVAILABLE}")
    print(f"Matched Skills ({gaps['coverage_percent']}%): {', '.join(gaps['matched_skills']) or 'None'}")
    print(f"Missing Skills: {', '.join(gaps['missing_skills']) or 'None'}")
    print("\nGenerated Roadmap:")
    for item in result["roadmap"]:
        print(f"  Week {item['week']}: {item['focus']} -> {item['deliverable']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
