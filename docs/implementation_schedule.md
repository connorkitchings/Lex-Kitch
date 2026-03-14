# Implementation Schedule

## Current Status

Lex-Kitch is in active alpha hardening. The repository has moved beyond template initialization and
is now focused on making the legal-engineering workflow deterministic, reviewable, and internally
consistent.

## Current Workstreams

| Track | Task | Status | Notes |
|------|------|--------|-------|
| Docs/PM | Realign repo docs, workflow references, and metadata to Lex-Kitch | ✅ Done | README, contributing guide, schedule, and workflow references updated. |
| Feature/Core | Rename `vibe_coding` package surface to `lex_kitch` and remove template-era placeholder modules | ✅ Done | Retained package surface now centers on config, logging, and audit logic. |
| Feature/Core | Refactor adversarial review into reusable package logic with thin CLI wrapper | ✅ Done | `core/auditor.py` now delegates to `src/lex_kitch/audit/`. |
| DevEx/CI | Add focused regression coverage for workflow consistency and auditor behavior | ✅ Done | Focused tests added and validated with `uv run pytest -q`. |
| Docs/PM | Archive obsolete template guides and retire dormant template helper scripts | ✅ Done | Archived template-only docs, rewrote live AI guidance, and removed dormant template helpers. |
| Feature/Core | Harden XML redline support for text spanning multiple Word runs | ✅ Done | `tools/xml_editor.py` now supports paragraph-local multi-run replacements with tracked changes and regression coverage. |
| Docs/PM | Expand playbook coverage beyond commercial leases | ✅ Done | Added an initial MSA playbook, audit skill, and weak-sample artifact. |

## Next Priorities

1. Decide whether archived template guides should eventually be deleted after a short retention window.
2. Consider whether `tools/xml_editor.py` should later preserve run-by-run styling beyond the first-run formatting rule.
3. Decide whether the next contract family should be NDA, employment, or a synthesized MSA corpus.
