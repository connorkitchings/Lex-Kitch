import sys
from pathlib import Path

import typer
from rich.console import Console

ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

app = typer.Typer(help="Adversarial Audit Loop for Lex-Kitch")
console = Console()


@app.command()
def review(
    audit_file: Path,
    deal_sheet: Path = typer.Option(
        Path("data/projects/master_deal_sheet.json"),
        "--deal-sheet",
        help="Path to the master deal sheet JSON.",
    ),
    output_path: Path | None = typer.Option(
        None,
        "--output",
        help="Optional path for the generated critique markdown.",
    ),
):
    """Run adversarial review against an audit report and deal sheet."""

    from lex_kitch.audit import load_deal_sheet, render_markdown, review_audit_report

    if not audit_file.exists():
        console.print(f"[bold red]Error:[/] Audit file {audit_file} not found.")
        raise typer.Exit(1)

    try:
        audit_results = audit_file.read_text(encoding="utf-8")
        deal_sheet_data = load_deal_sheet(deal_sheet)
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[bold red]Error:[/] {exc}")
        raise typer.Exit(1) from exc

    console.print("[bold blue]Starting Adversarial Loop...[/]")
    console.print(f"Loaded audit report: {audit_file}")
    console.print(f"Loaded master deal sheet: {deal_sheet}")

    result = review_audit_report(audit_results, deal_sheet_data)
    critique = render_markdown(result)
    critique_file = output_path or audit_file.parent / (
        f"{audit_file.stem}_adversarial_critique.md"
    )

    critique_file.write_text(critique, encoding="utf-8")

    console.print("[bold green]Adversarial critique generated.[/]")
    console.print(critique)
    console.print(f"[bold green]Critique saved to {critique_file}[/]")


if __name__ == "__main__":
    app()
