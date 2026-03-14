import os
import shutil
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import typer

app = typer.Typer(help="XML-First DOCX Manipulator for Lex-Kitch")

# Namespaces for WordprocessingML
NAMESPACES = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "xml": "http://www.w3.org/XML/1998/namespace",
}
for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)

RUN_TAG = f"{{{NAMESPACES['w']}}}r"
TEXT_TAG = f"{{{NAMESPACES['w']}}}t"
DELETE_TAG = f"{{{NAMESPACES['w']}}}del"
DELETE_TEXT_TAG = f"{{{NAMESPACES['w']}}}delText"
INSERT_TAG = f"{{{NAMESPACES['w']}}}ins"
RUN_PROPERTIES_TAG = f"{{{NAMESPACES['w']}}}rPr"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


@dataclass(frozen=True)
class ParagraphRun:
    child_index: int
    text: str
    start: int
    end: int
    run_properties: ET.Element | None


def get_next_revision_id(root: ET.Element) -> int:
    """
    Finds the maximum w:id used in any revision tags across the document
    and returns the next available integer ID to prevent collisions.
    """
    max_id = 0
    revision_tags = [".//w:ins", ".//w:del", ".//w:rPrChange", ".//w:pPrChange"]
    for tag in revision_tags:
        for el in root.findall(tag, NAMESPACES):
            w_id = el.attrib.get(f"{{{NAMESPACES['w']}}}id")
            if w_id and w_id.isdigit():
                max_id = max(max_id, int(w_id))
    return max_id + 1


def _clone_element(element: ET.Element | None) -> ET.Element | None:
    if element is None:
        return None
    return ET.fromstring(ET.tostring(element))


def _copy_run_properties(run: ET.Element) -> ET.Element | None:
    return _clone_element(run.find("w:rPr", NAMESPACES))


def _get_run_text(run: ET.Element) -> str:
    return "".join(node.text or "" for node in run.findall("w:t", NAMESPACES))


def _set_text_with_spacing(node: ET.Element, text: str) -> None:
    if text.startswith(" ") or text.endswith(" "):
        node.set(XML_SPACE, "preserve")
    node.text = text


def _make_text_run(text: str, run_properties: ET.Element | None) -> ET.Element:
    run = ET.Element(RUN_TAG)
    cloned_properties = _clone_element(run_properties)
    if cloned_properties is not None:
        run.append(cloned_properties)
    text_node = ET.SubElement(run, TEXT_TAG)
    _set_text_with_spacing(text_node, text)
    return run


def _make_revision_node(
    tag_name: str,
    text_tag: str,
    text: str,
    run_properties: ET.Element | None,
    revision_id: int,
    author: str,
    timestamp: str,
) -> ET.Element:
    node = ET.Element(
        tag_name,
        {
            f"{{{NAMESPACES['w']}}}id": str(revision_id),
            f"{{{NAMESPACES['w']}}}author": author,
            f"{{{NAMESPACES['w']}}}date": timestamp,
        },
    )
    run = ET.SubElement(node, RUN_TAG)
    cloned_properties = _clone_element(run_properties)
    if cloned_properties is not None:
        run.append(cloned_properties)
    text_node = ET.SubElement(run, text_tag)
    _set_text_with_spacing(text_node, text)
    return node


def _collect_paragraph_runs(paragraph: ET.Element) -> tuple[list[ParagraphRun], str]:
    runs: list[ParagraphRun] = []
    cursor = 0

    for child_index, child in enumerate(list(paragraph)):
        if child.tag != RUN_TAG:
            continue

        text = _get_run_text(child)
        if not text:
            continue

        runs.append(
            ParagraphRun(
                child_index=child_index,
                text=text,
                start=cursor,
                end=cursor + len(text),
                run_properties=_copy_run_properties(child),
            )
        )
        cursor += len(text)

    return runs, "".join(run.text for run in runs)


def _replace_last_match_in_paragraph(
    paragraph: ET.Element,
    search_text: str,
    insert_text: str,
    current_id: int,
    author: str,
    timestamp: str,
) -> tuple[bool, int]:
    runs, paragraph_text = _collect_paragraph_runs(paragraph)
    match_start = paragraph_text.rfind(search_text)
    if match_start == -1:
        return False, current_id

    match_end = match_start + len(search_text)
    overlapping_runs = [
        run for run in runs if run.end > match_start and run.start < match_end
    ]
    if not overlapping_runs:
        return False, current_id

    first_run = overlapping_runs[0]
    last_run = overlapping_runs[-1]
    prefix = first_run.text[: match_start - first_run.start]
    suffix = last_run.text[match_end - last_run.start :]
    run_properties = first_run.run_properties

    replacement_nodes: list[ET.Element] = []
    if prefix:
        replacement_nodes.append(_make_text_run(prefix, first_run.run_properties))

    replacement_nodes.append(
        _make_revision_node(
            DELETE_TAG,
            DELETE_TEXT_TAG,
            search_text,
            run_properties,
            current_id,
            author,
            timestamp,
        )
    )
    current_id += 1

    if insert_text:
        replacement_nodes.append(
            _make_revision_node(
                INSERT_TAG,
                TEXT_TAG,
                insert_text,
                run_properties,
                current_id,
                author,
                timestamp,
            )
        )
        current_id += 1

    if suffix:
        replacement_nodes.append(_make_text_run(suffix, last_run.run_properties))

    children = list(paragraph)
    for child_index in range(last_run.child_index, first_run.child_index - 1, -1):
        paragraph.remove(children[child_index])

    for node in reversed(replacement_nodes):
        paragraph.insert(first_run.child_index, node)

    return True, current_id


def _inject_redlines_into_tree(
    root: ET.Element,
    search_text: str,
    insert_text: str,
    author: str,
) -> bool:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    current_id = get_next_revision_id(root)
    modified = False

    for paragraph in root.findall(".//w:p", NAMESPACES):
        while True:
            replaced, current_id = _replace_last_match_in_paragraph(
                paragraph,
                search_text,
                insert_text,
                current_id,
                author,
                timestamp,
            )
            if not replaced:
                break
            modified = True

    return modified


@app.command()
def extract(docx_path: Path, output_dir: Path):
    """
    Unzip a .docx file into its constituent XML parts.
    """
    if not docx_path.exists():
        typer.echo(f"Error: File {docx_path} does not exist.", err=True)
        raise typer.Exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(docx_path, "r") as zip_ref:
        zip_ref.extractall(output_dir)

    typer.echo(f"Successfully extracted {docx_path} to {output_dir}")


@app.command()
def build(input_dir: Path, output_docx: Path):
    """
    Re-zip an extracted directory back into a .docx file.
    """
    if not input_dir.exists() or not input_dir.is_dir():
        typer.echo(f"Error: Directory {input_dir} does not exist.", err=True)
        raise typer.Exit(1)

    with zipfile.ZipFile(output_docx, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(input_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, input_dir)
                zipf.write(file_path, arcname)

    typer.echo(f"Successfully built {output_docx} from {input_dir}")


@app.command()
def inject_redline(
    docx_path: Path,
    output_path: Path,
    search_text: str,
    insert_text: str,
    author: str = "Lex-Kitch AI",
):
    """
    Injects a tracked change (redline) by replacing `search_text` with `insert_text`.
    It uses native Word w:ins and w:del tags to track changes properly.
    """
    if not search_text:
        typer.echo("Error: search_text must not be empty.", err=True)
        raise typer.Exit(1)

    temp_dir = Path(tempfile.mkdtemp(prefix="lex_kitch_docx_"))

    try:
        extract(docx_path, temp_dir)

        document_xml_path = temp_dir / "word" / "document.xml"
        if not document_xml_path.exists():
            typer.echo("Error: word/document.xml not found. Invalid docx.", err=True)
            raise typer.Exit(1)

        tree = ET.parse(document_xml_path)
        root = tree.getroot()

        modified = _inject_redlines_into_tree(root, search_text, insert_text, author)

        if modified:
            tree.write(document_xml_path, xml_declaration=True, encoding="UTF-8")
            typer.echo("Injected native tracked changes successfully.")
        else:
            typer.echo(f"Search text '{search_text}' not found.", err=True)

        build(temp_dir, output_path)
    finally:
        if temp_dir.exists():
            shutil.rmtree(temp_dir)


if __name__ == "__main__":
    app()
