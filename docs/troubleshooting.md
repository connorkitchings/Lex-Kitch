# Troubleshooting

## `uv run pytest` fails because `pytest` is missing

```bash
uv sync --extra dev
```

## Auditor cannot find the master deal sheet

- Confirm `data/projects/master_deal_sheet.json` exists.
- If using a different file, pass `--deal-sheet <path>` to `core/auditor.py`.

## Auditor finds no issues when the report should fail

- Confirm the report includes explicit extracted values such as `Monthly Rent` or
  `Commencement Date`.
- Confirm the report actually records the unresolved risk or trap; deterministic review cannot
  infer omissions that are not represented in the input.

## Health-check confusion

- The repository uses `.agent/workflows/health-check.md` as guidance.
- There is no tracked shell script for health checks in this repo.
