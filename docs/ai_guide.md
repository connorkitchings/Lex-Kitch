# AI Guide

This is the shortest path to productive work in Lex-Kitch.

## Read-First Order

1. `README.md`
2. `.agent/CONTEXT.md`
3. `docs/project_charter.md`
4. `docs/implementation_schedule.md`
5. latest `session_logs/`

## Working Rules

- Start with `.agent/skills/start-session/SKILL.md`.
- End with `.agent/skills/end-session/SKILL.md`.
- Use `data/projects/master_deal_sheet.json` as the source of truth for matter terms.
- Ground drafting and audit logic in `data/playbooks/`.
- Run the health-check workflow in `.agent/workflows/health-check.md` before proposing a commit.

## Practical Commands

```bash
uv sync --extra dev
uv run python tools/xml_editor.py --help
uv run python core/auditor.py --help
uv run ruff format .
uv run ruff check .
uv run pytest -q
```

## Current Priorities

- Harden `tools/xml_editor.py` for multi-run tracked redlines.
- Expand playbook coverage beyond commercial leases.
- Keep agent-facing docs and helper tooling aligned with Lex-Kitch rather than the archived template materials.
