"""Unit tests for the Multi-Agent Career Planning and Guidance System."""

import json
import pytest
from agent import run_local_demo
from main import main
from tools import analyze_skill_gap, generate_learning_milestones


def test_analyze_skill_gap_partial_match():
    result = analyze_skill_gap(
        current_skills=[" python ", "SQL", "git"],
        target_role="Student Researcher (AI/ML)",
    )
    assert result["benchmark_found"] is True
    assert result["resolved_role"] == "Student Researcher (AI/ML)"
    assert result["matched_skills"] == ["Python", "SQL", "Git"]
    assert "Machine Learning" in result["missing_skills"]
    assert 0.0 < result["coverage_percent"] < 100.0


def test_analyze_skill_gap_unknown_role_falls_back():
    result = analyze_skill_gap(
        current_skills=["Python", "Git"],
        target_role="Unknown Role",
    )
    assert result["benchmark_found"] is False
    assert result["resolved_role"] == "AI/ML Research Intern"


def test_generate_learning_milestones_empty_skills():
    milestones = generate_learning_milestones(missing_skills=[], weeks=4)
    assert len(milestones) == 1
    assert milestones[0]["week"] == 1


def test_generate_learning_milestones_invalid_weeks():
    with pytest.raises(ValueError):
        generate_learning_milestones(missing_skills=["PyTorch"], weeks=0)


def test_run_local_demo_structure():
    demo = run_local_demo(
        current_skills=["Python", "SQL", "Git"],
        target_role="Software Engineering Intern",
        weeks=4,
    )
    assert demo["target_role"] == "Software Engineering Intern"
    assert "skill_gap_analysis" in demo
    assert len(demo["roadmap"]) == len(demo["skill_gap_analysis"]["missing_skills"])


def test_cli_json_output(capsys):
    exit_code = main(
        ["--skills", "Python", "Git", "--role", "AI/ML Research Intern", "--json"]
    )
    assert exit_code == 0
    captured = capsys.readouterr()
    parsed = json.loads(captured.out)
    assert parsed["target_role"] == "AI/ML Research Intern"
    assert "roadmap" in parsed
