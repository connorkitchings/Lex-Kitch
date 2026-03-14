"""Reusable adversarial review logic for Lex-Kitch audit reports."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from lex_kitch.core.config import settings


@dataclass(frozen=True)
class CritiqueFinding:
    """A single adversarial finding."""

    severity: str
    category: str
    title: str
    detail: str
    action_required: str


@dataclass(frozen=True)
class ReviewResult:
    """Structured result returned by the adversarial reviewer."""

    findings: list[CritiqueFinding] = field(default_factory=list)

    @property
    def is_clean(self) -> bool:
        return not self.findings


def load_deal_sheet(path: Path | None = None) -> dict[str, Any]:
    """Load the master deal sheet as JSON."""

    deal_sheet_path = path or settings.master_deal_sheet_path
    try:
        return json.loads(deal_sheet_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"Master deal sheet not found: {deal_sheet_path}"
        ) from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Master deal sheet is not valid JSON: {deal_sheet_path}"
        ) from exc


def review_audit_report(audit_report: str, deal_sheet: dict[str, Any]) -> ReviewResult:
    """Review an audit report against the master deal sheet and known risk cues."""

    findings: list[CritiqueFinding] = []

    rent_amount = _extract_currency(audit_report, "Monthly Rent")
    expected_rent = deal_sheet.get("monthly_rent_amount")
    if (
        rent_amount is not None
        and expected_rent is not None
        and rent_amount != expected_rent
    ):
        findings.append(
            CritiqueFinding(
                severity="critical",
                category="critical_data_mismatch",
                title="Monthly rent does not match the master deal sheet",
                detail=(
                    f"Audit report extracted ${rent_amount:,}, "
                    f"but the master deal sheet requires ${expected_rent:,}."
                ),
                action_required=(
                    f"Correct the rent amount to ${expected_rent:,} "
                    "everywhere the report or proposed redlines rely on it."
                ),
            )
        )

    commencement_date = _extract_date(
        audit_report, "Commencement Date"
    ) or _extract_date(audit_report, "Rent Commencement Date")
    expected_date = deal_sheet.get("rent_commencement_date")
    if commencement_date and expected_date and commencement_date != expected_date:
        findings.append(
            CritiqueFinding(
                severity="critical",
                category="critical_data_mismatch",
                title="Commencement date does not match the master deal sheet",
                detail=(
                    f"Audit report extracted {commencement_date}, "
                    f"but the master deal sheet requires {expected_date}."
                ),
                action_required=(
                    f"Update the commencement date to {expected_date} "
                    "and re-check linked rent and possession provisions."
                ),
            )
        )

    lowered = audit_report.lower()
    if "quality control trap" in lowered or 'left "as-is"' in lowered:
        findings.append(
            CritiqueFinding(
                severity="high",
                category="risk_gap",
                title="Audit report leaves a flagged environmental issue unresolved",
                detail=(
                    "The report acknowledges an environmental-risk trap without "
                    "proposing the "
                    "firm-approved landlord representation or an equivalent mitigation."
                ),
                action_required=(
                    "Add the missing environmental fallback language from the "
                    "commercial lease "
                    "playbook and re-run adversarial review."
                ),
            )
        )

    if "hazardous materials" in lowered and "action directed" in lowered:
        findings.append(
            CritiqueFinding(
                severity="medium",
                category="missed_cross_reference",
                title="Report likely missed a defined-term cross-reference",
                detail=(
                    "The report references environmental risk cues but does not "
                    "confirm whether "
                    "defined terms or related sections change the indemnity analysis."
                ),
                action_required=(
                    "Cross-check defined terms and any environmental schedules "
                    "before finalizing "
                    "the critique."
                ),
            )
        )

    return ReviewResult(findings=findings)


def render_markdown(result: ReviewResult) -> str:
    """Render structured findings to the critique markdown format used by the CLI."""

    if result.is_clean:
        body = (
            "CRITIQUE:\n"
            "1. No critical data mismatches or unresolved risk gaps were detected.\n\n"
            "ACTION REQUIRED: None."
        )
    else:
        lines = ["CRITIQUE:"]
        for index, finding in enumerate(result.findings, start=1):
            title = finding.title
            detail = finding.detail
            lines.append(f"{index}. **{title}**: {detail}")
        action_items = " ".join(f.action_required for f in result.findings)
        body = "\n".join(lines) + f"\n\nACTION REQUIRED: {action_items}"

    return "# Adversarial Critique\n\n" + body + "\n"


def _extract_currency(report: str, label: str) -> int | None:
    pattern = rf"\*\*{re.escape(label)}\*\*:\s*\$([0-9,]+)"
    match = re.search(pattern, report)
    if not match:
        return None
    return int(match.group(1).replace(",", ""))


def _extract_date(report: str, label: str) -> str | None:
    pattern = rf"\*\*{re.escape(label)}\*\*:\s*([0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}})"
    match = re.search(pattern, report)
    if not match:
        return None
    return match.group(1)
