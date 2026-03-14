"""CLI integration tests for core/auditor.py."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_auditor_cli_writes_critique_file(tmp_path: Path) -> None:
    audit_file = tmp_path / "audit.md"
    output_file = tmp_path / "critique.md"
    audit_file.write_text(
        (ROOT / "data/test_samples/mimic_audit_results.md").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "core/auditor.py"),
            str(audit_file),
            "--deal-sheet",
            str(ROOT / "data/projects/master_deal_sheet.json"),
            "--output",
            str(output_file),
        ],
        capture_output=True,
        text=True,
        check=False,
        cwd=ROOT,
    )

    assert result.returncode == 0
    assert output_file.exists()
    assert "Monthly rent does not match the master deal sheet" in output_file.read_text(
        encoding="utf-8"
    )


def test_auditor_cli_fails_for_missing_deal_sheet(tmp_path: Path) -> None:
    audit_file = tmp_path / "audit.md"
    audit_file.write_text("# Audit\n", encoding="utf-8")

    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "core/auditor.py"),
            str(audit_file),
            "--deal-sheet",
            str(tmp_path / "missing.json"),
        ],
        capture_output=True,
        text=True,
        check=False,
        cwd=ROOT,
    )

    assert result.returncode == 1
    assert "Master deal sheet not found" in result.stdout
