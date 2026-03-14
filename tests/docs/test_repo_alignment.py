"""Regression tests for repo identity and workflow references."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_front_door_files_use_lex_kitch_identity() -> None:
    files = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        ROOT / "CONTRIBUTING.md",
        ROOT / "docs/index.md",
        ROOT / "docs/project_charter.md",
    ]

    for path in files:
        content = path.read_text(encoding="utf-8")
        assert "Lex-Kitch" in content


def test_no_active_workflow_points_to_health_check_shell_script() -> None:
    files = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        ROOT / ".agent/skills/end-session/SKILL.md",
        ROOT / "docs/troubleshooting.md",
        ROOT / "docs/runbook.md",
    ]

    for path in files:
        content = path.read_text(encoding="utf-8")
        assert "health-check.sh" not in content


def test_active_docs_do_not_reference_archived_template_materials() -> None:
    files = [
        ROOT / "README.md",
        ROOT / "docs/index.md",
        ROOT / "docs/ai_guide.md",
        ROOT / "docs/ai_session_templates.md",
        ROOT / "mkdocs.yml",
    ]

    blocked_terms = [
        "template_starting_guide.md",
        "init_template.py",
        "init_session.py",
    ]

    for path in files:
        content = path.read_text(encoding="utf-8")
        for blocked_term in blocked_terms:
            assert blocked_term not in content
