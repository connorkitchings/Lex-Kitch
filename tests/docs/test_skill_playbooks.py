"""Regression tests for skill and playbook coverage."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_msa_skill_and_playbook_are_present() -> None:
    playbook = ROOT / "data/playbooks/msa_standard.md"
    skill = ROOT / ".agent/skills/msa-audit/SKILL.md"
    catalog = ROOT / ".agent/skills/CATALOG.md"

    assert playbook.exists()
    assert skill.exists()

    playbook_content = playbook.read_text(encoding="utf-8")
    skill_content = skill.read_text(encoding="utf-8")
    catalog_content = catalog.read_text(encoding="utf-8")

    for heading in ["Indemnification", "Limitation of Liability", "Confidentiality"]:
        assert heading in playbook_content
        assert heading in skill_content

    assert "data/playbooks/msa_standard.md" in skill_content
    assert "msa-audit" in catalog_content
