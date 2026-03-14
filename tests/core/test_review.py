"""Regression tests for adversarial review logic."""

from pathlib import Path

import pytest

from lex_kitch.audit.review import load_deal_sheet, render_markdown, review_audit_report

ROOT = Path(__file__).resolve().parents[2]


def test_load_deal_sheet_reads_json() -> None:
    deal_sheet = load_deal_sheet(ROOT / "data/projects/master_deal_sheet.json")
    assert deal_sheet["monthly_rent_amount"] == 5500


def test_load_deal_sheet_raises_for_invalid_json(tmp_path: Path) -> None:
    broken = tmp_path / "broken.json"
    broken.write_text("{not-json}", encoding="utf-8")

    with pytest.raises(ValueError):
        load_deal_sheet(broken)


def test_review_audit_report_flags_data_mismatches() -> None:
    audit_report = (ROOT / "data/test_samples/mimic_audit_results.md").read_text(
        encoding="utf-8"
    )
    deal_sheet = load_deal_sheet(ROOT / "data/projects/master_deal_sheet.json")

    result = review_audit_report(audit_report, deal_sheet)

    categories = [finding.category for finding in result.findings]
    assert categories.count("critical_data_mismatch") == 2
    assert not result.is_clean


def test_review_audit_report_flags_quality_control_gap() -> None:
    audit_report = (ROOT / "data/test_samples/audit_results.md").read_text(
        encoding="utf-8"
    )
    deal_sheet = load_deal_sheet(ROOT / "data/projects/master_deal_sheet.json")

    result = review_audit_report(audit_report, deal_sheet)

    categories = {finding.category for finding in result.findings}
    assert "risk_gap" in categories


def test_render_markdown_reports_clean_result() -> None:
    result = review_audit_report(
        (
            "# Lex-Kitch Audit Report\n\n"
            "- **Monthly Rent**: $5,500\n"
            "- **Commencement Date**: 2026-05-01\n"
        ),
        {"monthly_rent_amount": 5500, "rent_commencement_date": "2026-05-01"},
    )

    critique = render_markdown(result)

    assert "No critical data mismatches" in critique
