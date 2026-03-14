# Development Standards

## Engineering Priorities

- Keep changes small and reviewable.
- Prefer deterministic logic over opaque heuristics.
- Update docs when operator behavior changes.
- Add focused regression tests for new logic and failure modes.

## Legal-Engineering Rules

- Do not generate clause language without checking the relevant playbook.
- Do not treat parsed document text as authoritative if formatting or revision structure matters.
- Do not bypass adversarial review for risk-sensitive drafting or audit changes.
- Do not change matter-specific terms without reconciling them against the master deal sheet.

## Python Standards

- Use type hints for public functions.
- Keep CLI entrypoints thin; move logic into reusable package modules.
- Use `ruff` for formatting and linting.
- Use `pytest` for regression coverage.

## Review Standard

Review changes for:

- broken workflow references
- mismatched legal source-of-truth usage
- silent data mismatches
- brittle document-handling assumptions
- missing tests for new logic
