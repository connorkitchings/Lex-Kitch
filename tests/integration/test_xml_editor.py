"""Integration tests for the XML editor CLI."""

from __future__ import annotations

import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAMESPACES = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def _write_minimal_docx(path: Path, paragraph_children: str) -> None:
    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="{NAMESPACES["w"]}">
  <w:body>
    <w:p>
      {paragraph_children}
    </w:p>
  </w:body>
</w:document>
"""
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as docx:
        docx.writestr("word/document.xml", document_xml)


def _read_document_xml(path: Path) -> ET.Element:
    with zipfile.ZipFile(path, "r") as docx:
        xml_bytes = docx.read("word/document.xml")
    return ET.fromstring(xml_bytes)


def _run_inject_redline(
    input_docx: Path,
    output_docx: Path,
    search_text: str,
    insert_text: str,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools/xml_editor.py"),
            "inject-redline",
            str(input_docx),
            str(output_docx),
            search_text,
            insert_text,
        ],
        capture_output=True,
        text=True,
        check=False,
        cwd=ROOT,
    )


def test_inject_redline_preserves_single_run_behavior(tmp_path: Path) -> None:
    input_docx = tmp_path / "single-run.docx"
    output_docx = tmp_path / "single-run-out.docx"
    _write_minimal_docx(
        input_docx,
        "<w:r><w:t>Tenant shall indemnify and hold harmless Landlord.</w:t></w:r>",
    )

    result = _run_inject_redline(
        input_docx,
        output_docx,
        "indemnify and hold harmless",
        "carry the replacement clause",
    )

    root = _read_document_xml(output_docx)
    deleted = root.find(".//w:del/w:r/w:delText", NAMESPACES)
    inserted = root.find(".//w:ins/w:r/w:t", NAMESPACES)
    text_nodes = root.findall(".//w:p/w:r/w:t", NAMESPACES)

    assert result.returncode == 0
    assert deleted is not None and deleted.text == "indemnify and hold harmless"
    assert inserted is not None and inserted.text == "carry the replacement clause"
    assert [node.text for node in text_nodes] == ["Tenant shall ", " Landlord."]


def test_inject_redline_supports_multi_run_match_and_first_run_formatting(
    tmp_path: Path,
) -> None:
    input_docx = tmp_path / "multi-run.docx"
    output_docx = tmp_path / "multi-run-out.docx"
    _write_minimal_docx(
        input_docx,
        """
        <w:r>
          <w:rPr><w:b/></w:rPr>
          <w:t>Tenant shall indemnify, </w:t>
        </w:r>
        <w:r>
          <w:rPr><w:i/></w:rPr>
          <w:t>defend, and hold </w:t>
        </w:r>
        <w:r>
          <w:t>harmless Landlord.</w:t>
        </w:r>
        """,
    )

    result = _run_inject_redline(
        input_docx,
        output_docx,
        "indemnify, defend, and hold harmless",
        "replace the clause",
    )

    root = _read_document_xml(output_docx)
    inserted_run = root.find(".//w:ins/w:r", NAMESPACES)
    inserted_text = root.find(".//w:ins/w:r/w:t", NAMESPACES)
    deleted_text = root.find(".//w:del/w:r/w:delText", NAMESPACES)
    text_nodes = root.findall(".//w:p/w:r/w:t", NAMESPACES)

    assert result.returncode == 0
    assert deleted_text is not None
    assert deleted_text.text == "indemnify, defend, and hold harmless"
    assert inserted_text is not None and inserted_text.text == "replace the clause"
    assert [node.text for node in text_nodes] == ["Tenant shall ", " Landlord."]
    assert inserted_run is not None
    assert inserted_run.find(".//w:b", NAMESPACES) is not None
    assert inserted_run.find(".//w:i", NAMESPACES) is None


def test_inject_redline_handles_multiple_matches_in_one_paragraph(
    tmp_path: Path,
) -> None:
    input_docx = tmp_path / "repeated.docx"
    output_docx = tmp_path / "repeated-out.docx"
    _write_minimal_docx(
        input_docx,
        """
        <w:r><w:t>alpha beta </w:t></w:r>
        <w:r><w:t>gamma delta beta </w:t></w:r>
        <w:r><w:t>gamma</w:t></w:r>
        """,
    )

    result = _run_inject_redline(input_docx, output_docx, "beta gamma", "OMEGA")

    root = _read_document_xml(output_docx)
    deleted_nodes = root.findall(".//w:del/w:r/w:delText", NAMESPACES)
    inserted_nodes = root.findall(".//w:ins/w:r/w:t", NAMESPACES)

    assert result.returncode == 0
    assert [node.text for node in deleted_nodes] == ["beta gamma", "beta gamma"]
    assert [node.text for node in inserted_nodes] == ["OMEGA", "OMEGA"]


def test_inject_redline_emits_existing_no_match_message(tmp_path: Path) -> None:
    input_docx = tmp_path / "no-match.docx"
    output_docx = tmp_path / "no-match-out.docx"
    _write_minimal_docx(input_docx, "<w:r><w:t>Nothing to replace here.</w:t></w:r>")

    result = _run_inject_redline(
        input_docx,
        output_docx,
        "missing text",
        "replacement",
    )

    assert result.returncode == 0
    assert "Search text 'missing text' not found." in result.stderr
    assert output_docx.exists()
