# AI Session Templates

These are lightweight prompts for humans or agents who want a repeatable session rhythm in
Lex-Kitch.

## Session Start

```markdown
### Session Start

1. Read `README.md`, `.agent/CONTEXT.md`, and the latest session log.
2. Check `docs/implementation_schedule.md` for the current priority.
3. Confirm the branch is not `main`.
4. Summarize the user goal and the first planned action.
5. Do not draft legal changes without loading the relevant playbook and deal-sheet context.
```

## Session End

```markdown
### Session End

1. Summarize what changed and which commands were run.
2. Record blockers, next steps, and any new decisions.
3. Create a dated log in `session_logs/MM-DD-YYYY/`.
4. Update `docs/implementation_schedule.md` if task status changed.
5. Run the checks from `.agent/workflows/health-check.md`.
```

## Notes

- Prefer the start/end skills in `.agent/skills/` when working from the CLI.
- Keep logs concise and decision-oriented.
- Archived template guides live under `docs/archive/` and should not be treated as current workflow docs.
