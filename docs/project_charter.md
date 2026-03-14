# Project Charter

## Vision

Build a legal-engineering framework where document edits are traceable, grounded, and reviewable.

## Product Definition

- **Project name**: Lex-Kitch
- **Primary goal**: Produce reliable legal drafting and audit tooling with XML-first document
  mutation and adversarial QA.
- **Repository focus**: Python tools, operator workflows, and documentation for legal-engineering
  tasks rather than generic template scaffolding.

## Core Principles

- **Zero-Trust Drafting**: Generated language must be tied back to approved playbooks.
- **XML-First Mutation**: `.docx` edits should preserve structure and tracked changes.
- **Single Source of Truth**: Matter terms come from `data/projects/master_deal_sheet.json`.
- **Mandatory Adversarial Review**: Draft outputs are incomplete until challenged by a reviewer pass.

## Near-Term Scope

- Harden `tools/xml_editor.py` for practical document editing workflows.
- Maintain commercial lease playbooks as the initial ground-truth corpus.
- Refactor adversarial review into reusable package logic with deterministic findings.
- Align repository metadata and operator docs with the Lex-Kitch identity.

## Out of Scope

- Live LLM orchestration in this phase.
- Production deployment automation.
- Generic ML or analytics pipeline examples unrelated to legal-engineering.

## Decision Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-03-14 | Transition repository from Vibe Coding template to Lex-Kitch | The repository now serves a concrete legal-engineering product, not a reusable data-science template. |
