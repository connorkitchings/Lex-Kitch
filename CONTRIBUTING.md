# Contributing to Lex-Kitch

## Working Rules

- Never work on `main`.
- Start with `.agent/skills/start-session/SKILL.md`.
- End with `.agent/skills/end-session/SKILL.md`.
- Keep changes small, testable, and grounded in the playbooks and master deal sheet.

## Setup

```bash
uv sync --extra dev
uv run ruff format .
uv run ruff check .
uv run pytest -q
```

## Development Expectations

- Use `tools/xml_editor.py` for `.docx` manipulation rather than lossy text extraction.
- Treat `data/playbooks/` as the ground truth for drafting and audit guidance.
- Run adversarial review for any change that affects clause analysis or redline generation.
- Update docs when workflows, interfaces, or operator expectations change.

## Before Opening a PR

- Review `.agent/workflows/health-check.md`.
- Create a session log for the work.
- Update `docs/implementation_schedule.md` when task status changes.
- Confirm the branch is not `main`.
