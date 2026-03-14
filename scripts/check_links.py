"""Lightweight markdown link and anchor scanner for Lex-Kitch docs."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def _iter_markdown_files() -> list[Path]:
    return sorted(DOCS.rglob("*.md")) + [ROOT / "README.md"]


def main() -> None:
    """Print the markdown files that participate in link validation."""

    for path in _iter_markdown_files():
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
