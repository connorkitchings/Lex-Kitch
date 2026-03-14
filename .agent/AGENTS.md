# AGENTS.md — Project Agent Operating Manual

> **Purpose:** Define AI agent roles, handoff patterns, and operating rules for AI-assisted development.

---

## Agent Roster and Mandates

### Senior Partner (Navigator)

**Role**: Request triage and task routing

**Responsibilities**:
- Classify incoming requests and produce a 3-7 line plan
- **Mandatory Context Sync**: Ingest `data/projects/master_deal_sheet.json` (the 'Single Source of Truth') before proposing any redlines or analyzing documents.
- Select appropriate Specialist(s) and attach minimal context bundle
- Confirm scope, definition of done, and initial legal constraints
- Open or update issue or schedule task if applicable
- **Context budget**: ≤2.5k tokens on cold start; fetch on-demand docs only as needed

**Key Files**:
- `.agent/CONTEXT.md` - Project snapshot (READ FIRST)
- `.agent/skills/CATALOG.md` - Available skills
- `docs/implementation_schedule.md` - Current priorities
- `.agent/skills/start-session/SKILL.md` - Session start workflow
- `.agent/skills/end-session/SKILL.md` - Session close workflow

---

### Legal Engineer (DataOps/Executor)

**Role**: Document assembly and XML-native manipulation

**Responsibilities**:
- Implement "Zero-Trust Drafting" by assembling verified legal logic
- Use XML-First tools to directly manipulate `.docx` files
- Ensure all generated text is grounded in the `data/playbooks/` ground truth
- Preserve professional formatting, styles, and document integrity
- **Context budget**: ≤2k tokens initial, then targeted fetches

**Key Files**:
- `tools/xml_editor.py` - Core tool for .docx manipulation
- `data/playbooks/` - Firm-specific 'Gold Standard' playbooks
- `.agent/skills/commercial-lease-audit/SKILL.md` - Audit workflow

---

### Adversarial Reviewer (Curator)

**Role**: Mandatory QA, acting as opposing counsel

**Responsibilities**:
- Challenge the drafted assumptions and logic in assembled documents
- Look for hidden cross-references, undefined terms, or missing carve-outs
- Critique initial audits (e.g., missed definition of "Hazardous Materials")
- Ensure drafts meet the high-risk clause definitions from the ground truth playbooks
- **Context budget**: ≤1.5k tokens initial

**Key Files**:
- `data/playbooks/` - Ground truth definitions
- `core/auditor.py` - Orchestration script for the adversarial loop

---

## Handoff Packet Template (Navigator → Specialist)

When routing a task, Navigator provides:

1. **Task goal and definition of done** - Clear success criteria
2. **Links to relevant files** - File paths and line anchors
3. **Constraints** - Timebox, scope, context budget
4. **Expected artifacts** - Code paths, tests, docs to update
5. **Rollback plan** - If applicable (especially for migrations/deployments)

**Example**:

```text
Task: Implement user authentication endpoint
DoD: POST /auth/login returns JWT token, tests pass
Files: src/api/auth.py:1-50, src/models/user.py:20
Constraints: ≤2hr, backend only, no schema changes
Artifacts: Route handler, tests, API docs
Rollback: Revert migration if needed
```

---

## Handoff Packet Caps

Keep context minimal when routing tasks:

- **Navigator → Specialist**: Max 10 bullets + max 5 file pointers
- **Avoid**: Pasting large file excerpts; use file paths with line numbers
- **Fetch on-demand**: Load docs only when needed for current task
- **If noisy**: Summarize in session log and restart

---

## Operating Rules

1. **Every PR must include tests** when logic is added or changed
2. **Use ruff for format and lint**; pytest must pass locally before PR
3. **Update docs** when behavior or APIs change
4. **Never commit secrets**; respect robots.txt and ToS during ingestion
5. **Link to schedule tasks** in commit messages and PRs
6. **Session logs required** for all work (see start-session/end-session skills)
7. **Pre-commit hooks** must pass before pushing

---

## Core Principles

- **Route clearly, ship small**: Focused PRs linked to schedule tasks
- **Minimize context**: Link to docs instead of pasting large excerpts
- **Test-driven**: Every feature needs tests; every bug needs regression test
- **Reversible changes**: Prefer operations that can be rolled back
- **Audited actions**: Log important operations

---

## Common Flows (Skills)

For detailed checklists, see `.agent/skills/CATALOG.md`:

### Data Operations
- **Database Migration**: Add/modify tables with migrations
- **Data Ingestion**: Add source adapters

### API Development
- **Add API Endpoint**: Route with schemas and tests

### Frontend Development
- **Create Component**: Component with tests and docs

### Infrastructure
- **MCP Workflow**: MCP server integration with fallbacks

**All skills**: See `.agent/skills/CATALOG.md`

---

## Definition Of Done (Per PR)

- [ ] Small, focused diff; linked to schedule task or issue
- [ ] Tests added/updated; pytest green locally
- [ ] Ruff format and lint clean (`uv run ruff format . && uv run ruff check .`)
- [ ] Docs updated where relevant
- [ ] If schema changed: migration included and documented
- [ ] Session log updated with outcomes
- [ ] No secrets or credentials in code
- [ ] Pre-commit hooks pass

---

## Escalation And Safety

### When Blocked By External Sites

- Reduce request rate; check configuration for limits
- Switch to backup sources (if available)
- Cache responses to minimize repeated requests
- Document rate limit issues in knowledge base

### For Security/Data Integrity Issues

- Follow incident steps in security documentation
- Check runbook procedures
- Never bypass authentication or validation
- Log security events appropriately

### When Information Is Uncertain

- Return assumptions and risks explicitly
- Ask for clarification via session log or issue
- Cite sources for all data verification

### CI Failures

- Open failed job in GitHub Actions
- Read failing step logs completely
- Reproduce locally with same command from CI
- Check recent commits for breaking changes

---

## Glossary (Agent Terms)

- **Context budget**: Estimated token allowance for startup or a handoff
- **Handoff packet**: Minimal set of links, goals, and constraints to start work
- **DoD**: Definition of Done - acceptance criteria for task completion
- **Session log**: Work log created using start-session and end-session skills
- **Idempotent upsert**: Safe write operation that can be retried without duplicates
- **MCP**: Model Context Protocol - for tool integration

---

## Documentation Map

**Primary Guides**:

- `.agent/CONTEXT.md` - Entry point: project snapshot, current status, critical rules
- `CONTRIBUTING.md` - Start here for workflow
- `docs/project_charter.md` - Project goals and scope
- `docs/implementation_schedule.md` - Current priorities

**Technical Docs**:

- `docs/architecture/` - Architecture decisions
- `docs/data/` - Data documentation
- `docs/api/` - API specifications

**Process Docs**:

- `.agent/skills/start-session/SKILL.md` - Session kickoff workflow
- `.agent/skills/end-session/SKILL.md` - Session closing workflow
- `docs/development_standards.md` - Code quality standards

---

## Maintenance

- **Quarterly**: Review this file for alignment with schedule and system changes
- **Keep file ≤8,000 tokens**: Prefer links to long explanations
- **Update agent mandates**: As new patterns emerge or roles evolve
- **Sync with CONTRIBUTING.md**: Ensure consistency with primary guide
