import typer
from pathlib import Path
from rich.console import Console

app = typer.Typer(help="Playbook Synthesizer for Lex-Kitch")
console = Console()

def build_synthesis_prompt(files_content: dict) -> str:
    """
    Builds the prompt for the Senior Partner (Navigator) agent to synthesize the playbook.
    """
    prompt = f"""Task: Synthesize Gold Standard Playbook and Skill
Role: Senior Partner (Navigator)
DoD: Generate a unified PLAYBOOK.md and SKILL.md based on the provided source documents.

Instructions:
1. Analyze the provided 'Gold Standard' documents.
2. Identify consistent patterns, mandatory clauses, and risk tolerances across all documents.
3. CRITICAL CONSTRAINT: Look for 'Conflicts'. If two documents have materially different language or risk tolerances for the same clause (e.g., one requires a mutual indemnity, another accepts a one-way indemnity), you MUST flag this as a CONFLICT and halt synthesis for human review. Do not guess which is correct.

Source Documents:
"""
    for name, content in files_content.items():
        prompt += f"\n--- Document: {name} ---\n{content}\n"
        
    return prompt

@app.command()
def synthesize(
    input_dir: Path = typer.Argument(..., help="Directory containing Gold Standard files"), 
    output_dir: Path = typer.Argument(..., help="Directory to output SKILL.md and PLAYBOOK.md")
):
    """
    Reads a directory of 'Gold Standard' documents and synthesizes a unified PLAYBOOK.md and SKILL.md.
    """
    if not input_dir.exists() or not input_dir.is_dir():
        console.print(f"[bold red]Error:[/] Input directory {input_dir} does not exist.")
        raise typer.Exit(1)
        
    output_dir.mkdir(parents=True, exist_ok=True)
    
    files_content = {}
    for filepath in input_dir.glob("*.*"):
        if filepath.suffix in [".md", ".txt"]:
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    files_content[filepath.name] = f.read()
            except Exception as e:
                console.print(f"[bold yellow]Warning:[/] Failed to read {filepath.name}: {e}")
                
    if not files_content:
        console.print(f"[bold yellow]Warning:[/] No .md or .txt files found in {input_dir}.")
        raise typer.Exit(0)
        
    console.print(f"[bold blue]Loaded {len(files_content)} Gold Standard documents from {input_dir}[/]")
    console.print("[bold blue]Generating Synthesis Prompt for Senior Partner...[/]\n")
    
    prompt = build_synthesis_prompt(files_content)
    
    # In a real environment, this prompt is sent to the LLM backend.
    # We simulate the Senior Partner agent's analysis here.
    
    console.print("[bold yellow]Simulating Senior Partner Analysis...[/]")
    
    # Mocked conflict detection: Check if we intentionally planted a conflict for testing
    conflict_detected = False
    for content in files_content.values():
        if "CONFLICT_TRIGGER" in content:
            conflict_detected = True
            break
            
    if conflict_detected:
        console.print("\n[bold red]CONFLICT DETECTED BY SENIOR PARTNER:[/]")
        console.print("Documents contain contradictory language for a clause.")
        console.print("e.g. Document A requires a mutual indemnity, while Document B accepts a one-way indemnity.")
        console.print("[bold yellow]Action Required:[/] Human review needed to resolve this conflict before synthesis can proceed.")
        raise typer.Exit(1)
        
    console.print("[bold green]Analysis complete. No conflicts detected. Generating artifacts...[/]\n")
    
    # Mock generation of PLAYBOOK.md
    playbook_content = """# Unified Gold Standard Playbook

## Synthesized Patterns
- **Indemnification**: Always require mutual indemnification with carve-outs for gross negligence.
- **Force Majeure**: Must explicitly include pandemics and exclude rent abatement.
- **Governing Law**: Default to Delaware law unless otherwise specified.

## Mandatory Clauses
1. Mutual Indemnification
2. Force Majeure
3. Confidentiality (Standard 3-year term)
"""
    
    # Mock generation of SKILL.md
    skill_content = """# Skill: Synthesized Lease Audit

## Objective
Audit an agreement against the Unified Gold Standard Playbook.

## Ground Truth Sources
- `PLAYBOOK.md`

## Instructions
1. Check for Mutual Indemnification (ensure gross negligence carve-out).
2. Check Force Majeure (ensure pandemics included, rent abatement excluded).
3. Check Governing Law (must be Delaware).
"""

    playbook_path = output_dir / "PLAYBOOK.md"
    skill_path = output_dir / "SKILL.md"
    
    with open(playbook_path, "w", encoding="utf-8") as f:
        f.write(playbook_content)
        
    with open(skill_path, "w", encoding="utf-8") as f:
        f.write(skill_content)
        
    console.print(f"[bold green]Successfully synthesized![/]")
    console.print(f"Playbook saved to: {playbook_path}")
    console.print(f"Skill saved to: {skill_path}")

if __name__ == "__main__":
    app()
