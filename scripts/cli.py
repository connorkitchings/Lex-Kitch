"""Lex-Kitch utility CLI."""

import typer

from scripts.check_links import main as check_links_main
from scripts.vibe_sync import app as session_app

app = typer.Typer(help="Lex-Kitch utility commands.")
app.add_typer(session_app, name="session")


@app.command("check-links")
def check_links() -> None:
    """Validate documentation link anchors."""

    check_links_main()


if __name__ == "__main__":
    app()
