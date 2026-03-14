"""Project settings for Lex-Kitch."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Static settings for the current repository layout."""

    project_name: str = "Lex-Kitch"
    package_name: str = "lex_kitch"
    master_deal_sheet_path: Path = Path("data/projects/master_deal_sheet.json")


settings = Settings()
