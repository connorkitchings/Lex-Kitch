# Lex-Kitch

Lex-Kitch is an agentic legal-engineering framework for zero-trust drafting, XML-first `.docx`
editing, and adversarial review of legal work product.

## Current Focus

- XML-first manipulation of Word documents through native OpenXML edits.
- Ground-truth drafting against approved playbooks in `data/playbooks/`.
- Adversarial review using a master deal sheet and deterministic critique rules.
- Tight agent workflows for session logging, documentation, and review discipline.

## Quick Start

```bash
git checkout -b feat/your-task
uv sync --extra dev
uv run python tools/xml_editor.py --help
uv run python core/auditor.py --help
```

## Core Workflows

- Start a session with `.agent/skills/start-session/SKILL.md`.
- End a session with `.agent/skills/end-session/SKILL.md`.
- Follow the health check steps in `.agent/workflows/health-check.md`.
- Use `data/projects/master_deal_sheet.json` as the single source of truth for deal terms.

## Repository Map

```text
.
├── .agent/                  # Session workflows, context, and agent guidance
├── core/                    # Thin CLI entrypoints
├── data/
│   ├── playbooks/           # Ground-truth drafting guidance
│   ├── projects/            # Matter-specific source-of-truth data
│   └── test_samples/        # Example audit reports and documents
├── docs/                    # Product and process documentation
├── src/lex_kitch/           # Reusable Lex-Kitch Python package
├── tools/                   # XML and playbook tooling
└── tests/                   # Focused regression coverage
```

## Key Commands

```bash
# Format + lint
uv run ruff format .
uv run ruff check .

# Focused test suite
uv run pytest -q

# Adversarial review
uv run python core/auditor.py data/test_samples/mimic_audit_results.md
```

## Documentation

- `docs/getting_started.md`
- `docs/project_charter.md`
- `docs/implementation_schedule.md`
- `docs/runbook.md`
- `docs/troubleshooting.md`

## Status

Lex-Kitch is in alpha. The XML-first editor, playbook synthesis, and adversarial review loop are
present, but the framework is still being hardened around deterministic review logic and repository
alignment.
