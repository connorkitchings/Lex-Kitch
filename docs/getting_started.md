# Getting Started

## Prerequisites

- Python 3.10+
- `uv`
- Git

## Local Setup

```bash
git clone <repository-url>
cd Lex-Kitch
git checkout -b feat/your-task
uv sync --extra dev
```

## First Commands

```bash
uv run python tools/xml_editor.py --help
uv run python core/auditor.py --help
uv run ruff format .
uv run ruff check .
```

## Workflow

1. Read `.agent/CONTEXT.md`.
2. Start with `.agent/skills/start-session/SKILL.md`.
3. Use `data/projects/master_deal_sheet.json` before making drafting decisions.
4. Follow `.agent/workflows/health-check.md` before closing or proposing a commit.
