import zipfile
import xml.etree.ElementTree as ET
import os
import shutil
import typer
from pathlib import Path
from datetime import datetime, timezone

app = typer.Typer(help="XML-First DOCX Manipulator for Lex-Kitch")

# Namespaces for WordprocessingML
NAMESPACES = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'xml': 'http://www.w3.org/XML/1998/namespace'
}
for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)


def get_next_revision_id(root: ET.Element) -> int:
    """
    Finds the maximum w:id used in any revision tags across the document
    and returns the next available integer ID to prevent collisions.
    """
    max_id = 0
    revision_tags = ['.//w:ins', './/w:del', './/w:rPrChange', './/w:pPrChange']
    for tag in revision_tags:
        for el in root.findall(tag, NAMESPACES):
            w_id = el.attrib.get(f"{{{NAMESPACES['w']}}}id")
            if w_id and w_id.isdigit():
                max_id = max(max_id, int(w_id))
    return max_id + 1


@app.command()
def extract(docx_path: Path, output_dir: Path):
    """
    Unzip a .docx file into its constituent XML parts.
    """
    if not docx_path.exists():
        typer.echo(f"Error: File {docx_path} does not exist.", err=True)
        raise typer.Exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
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

    with zipfile.ZipFile(output_docx, 'w', zipfile.ZIP_DEFLATED) as zipf:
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
    author: str = "Lex-Kitch AI"
):
    """
    Injects a tracked change (redline) by replacing `search_text` with `insert_text`.
    It uses native Word w:ins and w:del tags to track changes properly.
    """
    temp_dir = Path(".tmp_docx")
    
    # 1. Extract
    extract(docx_path, temp_dir)
    
    document_xml_path = temp_dir / "word" / "document.xml"
    if not document_xml_path.exists():
        typer.echo("Error: word/document.xml not found. Invalid docx.", err=True)
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
        raise typer.Exit(1)
        
    # 2. Parse XML
    tree = ET.parse(document_xml_path)
    root = tree.getroot()
    
    current_id = get_next_revision_id(root)
    timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    
    modified = False
    
    # Iterate through all paragraph nodes
    for p_node in root.findall('.//w:p', NAMESPACES):
        # We iterate over a copy since we will mutate the children list
        children = list(p_node)
        for child in children:
            if child.tag == f"{{{NAMESPACES['w']}}}r":
                t_node = child.find('w:t', NAMESPACES)
                if t_node is not None and t_node.text and search_text in t_node.text:
                    text_content = t_node.text
                    
                    # Split text to handle prefix, target string, and suffix
                    parts = text_content.split(search_text)
                    new_elements = []
                    
                    for idx, part in enumerate(parts):
                        if part:  # The text before or after the match
                            r = ET.Element(f"{{{NAMESPACES['w']}}}r")
                            # Copy formatting properties
                            rPr = child.find('w:rPr', NAMESPACES)
                            if rPr is not None:
                                r.append(ET.fromstring(ET.tostring(rPr)))
                            t = ET.SubElement(r, f"{{{NAMESPACES['w']}}}t")
                            if part.startswith(' ') or part.endswith(' '):
                                t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                            t.text = part
                            new_elements.append(r)
                            
                        # If we're not at the last part, we just processed a segment before search_text
                        if idx < len(parts) - 1:
                            # 1. Create w:del for the deleted text
                            del_node = ET.Element(f"{{{NAMESPACES['w']}}}del", {
                                f"{{{NAMESPACES['w']}}}id": str(current_id),
                                f"{{{NAMESPACES['w']}}}author": author,
                                f"{{{NAMESPACES['w']}}}date": timestamp
                            })
                            current_id += 1
                            
                            del_r = ET.SubElement(del_node, f"{{{NAMESPACES['w']}}}r")
                            rPr = child.find('w:rPr', NAMESPACES)
                            if rPr is not None:
                                del_r.append(ET.fromstring(ET.tostring(rPr)))
                                
                            del_t = ET.SubElement(del_r, f"{{{NAMESPACES['w']}}}delText")
                            if search_text.startswith(' ') or search_text.endswith(' '):
                                del_t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                            del_t.text = search_text
                            new_elements.append(del_node)
                            
                            # 2. Create w:ins for the inserted text
                            if insert_text:
                                ins_node = ET.Element(f"{{{NAMESPACES['w']}}}ins", {
                                    f"{{{NAMESPACES['w']}}}id": str(current_id),
                                    f"{{{NAMESPACES['w']}}}author": author,
                                    f"{{{NAMESPACES['w']}}}date": timestamp
                                })
                                current_id += 1
                                
                                ins_r = ET.SubElement(ins_node, f"{{{NAMESPACES['w']}}}r")
                                if rPr is not None:
                                    ins_r.append(ET.fromstring(ET.tostring(rPr)))
                                    
                                ins_t = ET.SubElement(ins_r, f"{{{NAMESPACES['w']}}}t")
                                if insert_text.startswith(' ') or insert_text.endswith(' '):
                                    ins_t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                                ins_t.text = insert_text
                                new_elements.append(ins_node)
                    
                    # Replace the old w:r with the newly generated tracked elements
                    current_idx = list(p_node).index(child)
                    p_node.remove(child)
                    for new_el in reversed(new_elements):
                        p_node.insert(current_idx, new_el)
                        
                    modified = True

    if modified:
        tree.write(document_xml_path, xml_declaration=True, encoding='UTF-8')
        typer.echo(f"Injected native tracked changes successfully.")
    else:
        typer.echo(f"Search text '{search_text}' not found.", err=True)
        
    # 3. Rebuild
    build(temp_dir, output_path)
    
    # Cleanup
    if temp_dir.exists():
        shutil.rmtree(temp_dir)


if __name__ == "__main__":
    app()
