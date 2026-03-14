# Playbook Synthesizer Implementation Plan

## Objective
Create `tools/synthesizer.py` to act as the "Playbook Synthesizer". This tool will ingest a directory of 'Gold Standard' documents and use the Senior Partner (Navigator) persona to synthesize a unified `PLAYBOOK.md` and `SKILL.md`. It must include strict constraints to flag conflicts between documents instead of guessing.

## Phase 1: Tool Scaffolding
1. **Create `tools/synthesizer.py`**:
   - Built using `typer` for CLI interface.
   - Accepts `input_dir` (directory with raw gold standards) and `output_dir` (where to save results).
2. **Handoff Packet Generation**:
   - Read all `.md` and `.txt` files from `input_dir`.
   - Construct a synthesis prompt for the Senior Partner agent, enforcing the rules to find patterns, mandatory clauses, and risk tolerances.
   - Include the explicit constraint: "If two documents have materially different language or risk tolerances for the same clause... flag this as a CONFLICT and halt synthesis."
3. **Simulation and Output**:
   - Provide a simulated execution logic that detects conflicts (e.g., if a file contains `CONFLICT_TRIGGER`) and halts, or otherwise generates the unified `PLAYBOOK.md` and `SKILL.md`.

## Phase 2: Testing Setup
- Create a test directory with dummy Gold Standard files to verify the synthesizer can correctly output the unified playbook and skill, as well as halt when a conflict is introduced.