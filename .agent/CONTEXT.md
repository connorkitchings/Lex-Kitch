# Vibe Coding Template — AI Agent Context Brief

> **Entry point for all AI sessions.** Read this first, then load relevant skills.

---

## Project Snapshot

**Lex-Kitch**: Agentic legal-engineering framework.
**Stack**: Python 3.10+ · UV · Typer · OpenXML (`python-docx`/`lxml`)
**Status**: 🟢 Initializing Lex-Kitch Architecture (2026-03-14)

### Current State

- **Version**: 0.1.0 (Lex-Kitch Alpha)
- **Current Focus**: Building the XML-First Muscle and Ground Truth Playbooks
- **Next Milestone**: Implementing the Adversarial Loop
- **Previous**: Transitioned from generic Vibe-Coding to legal-engineering framework

## Recent Activity
- Redefined Agent Roles for Legal Engineering (Senior Partner, Legal Engineer, Adversarial Reviewer)
- Scaffolded commercial lease audit skill

### Architecture

**Lex-Kitch provides:**
- **Zero-Trust Drafting**: Assembly of verified legal logic over creative generation.
- **XML-First Document Manipulation**: Direct interaction with `.docx` OpenXML to preserve styles.
- **Adversarial Review Engine**: Mandatory multi-agent QA workflows.
- Agentic role-based session management.

---

## ⚠️ Critical Rules

1. **NEVER work on `main`**. Check branch: `git branch`. Create feature branch immediately if on main.
2. **Session logging required**. Every session creates a log in `session_logs/`.
3. **Zero-Trust Drafting**: All generated clauses MUST be cross-referenced against `data/playbooks/`.
4. **XML-First Modification**: Use `tools/xml_editor.py` (when implemented) for Word docs. Do NOT use standard text extraction if it strips formatting.
5. **Mandatory Adversarial Review**: Drafts are incomplete without a secondary critique phase.

<!-- ⚠️ TEMPLATE NOTE: Add project-specific critical rules here -->

---

## 5 Essential Commands

```bash
# Check branch (CRITICAL - never work on main)
git branch

# Setup (first time)
uv sync

# Development loop
uv run ruff format . && uv run ruff check .
uv run pytest

# Health check (before commits)
# Follow steps in .agent/workflows/health-check.md

# Session Management
uv run scripts/vibe_sync.py start
uv run scripts/vibe_sync.py end
```

---

## Entry Points by Task

### Starting a Session
→ **Read**: `.agent/CONTEXT.md` (this file)
→ **Then**: Load skill `.agent/skills/start-session/SKILL.md`
→ **Produces**: Planning output only (no code until user approves)

### During Development
→ **Skills**: `.agent/skills/CATALOG.md` for repeatable patterns
→ **Status**: Check `docs/implementation_schedule.md`

### Closing a Session
→ **Load skill**: `.agent/skills/end-session/SKILL.md`
→ **Required**: Create session log, health check, commit checklist
→ **Handoff**: Document context for next session

---

## Key Files (When You Need Them)

| Need | File |
|------|------|
| Agent guidance | `.agent/AGENTS.md` |
| Project overview | `README.md` |
| Full project map | `.codex/MAP.md` |
| Quick commands | `.codex/QUICKSTART.md` |
| Current priorities | `docs/implementation_schedule.md` |
| Development standards | `docs/development_standards.md` |
| Architecture decisions | `docs/architecture/adr/` |
| Session logs | `session_logs/` (read last 3-5) |

---

## Directory Structure

```
Vibe-Coding/
├── .agent/              # Skills, workflows, agent guidance
│   ├── CONTEXT.md       # This file
│   ├── skills/          # Task contracts (start/end session)
│   └── workflows/       # Health checks, automation
├── .codex/              # Quick reference (cached context)
│   ├── MAP.md           # Project tree
│   ├── QUICKSTART.md    # Essential commands
│   └── README.md        # Purpose explanation
├── src/                 # Source code
├── tests/               # Test suite
├── docs/                # Documentation
├── scripts/             # Utility scripts
├── session_logs/        # Session history
└── config/              # Configuration files
```

---

**Next**: Load skill for your current task from `.agent/skills/CATALOG.md`
