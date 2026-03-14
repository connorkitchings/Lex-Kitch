# Runbook

## Main Operator Commands

```bash
uv run python tools/xml_editor.py --help
uv run python core/auditor.py --help
uv run ruff format .
uv run ruff check .
uv run pytest -q
```

## Core Inputs

- `data/playbooks/` for approved drafting logic.
- `data/projects/master_deal_sheet.json` for matter-specific facts.
- `data/test_samples/` for example audit reports and sample documents.

## Expectations

- Run the health check workflow before proposing a commit.
- Create a session log for each working session.
- Keep critique outputs next to the source audit file unless an explicit output path is needed.

## Escalation

- If a playbook and a source document materially conflict, stop and flag for human review.
- If the deal sheet and extracted deal terms conflict, treat it as a critical data mismatch.
