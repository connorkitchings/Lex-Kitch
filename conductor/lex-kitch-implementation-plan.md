# Lex-Kitch Implementation Plan (Vibe-Coding v2 Integration)

## Objective
Implement the first phase of Lex-Kitch features—the XML-First Muscle, Ground Truth Playbook, and Adversarial Loop—while aligning the repository with the latest Vibe-Coding v2 template enhancements (Agent Roles, Context Management, and new directory structures).

## Phase 1: Re-aligning to Vibe-Coding v2 Structure
1. **Update Agent Roles (`.agent/AGENTS.md`)**:
   - Redefine roles to fit the legal context:
     - **Senior Partner (Navigator)**: Triage, task routing, and defining the initial legal constraints.
     - **Legal Engineer (DataOps/Executor)**: Implements the "Zero-Trust Drafting" and "XML-First" document assembly tasks.
     - **Adversarial Reviewer (Curator)**: Mandatory QA step acting as opposing counsel to challenge drafted assumptions.
2. **Update Context Brief (`.agent/CONTEXT.md`)**:
   - Establish Lex-Kitch project snapshot, "Zero-Trust Drafting" mandates, and XML-First directives.
3. **Migrate Skills**:
   - Move the newly scaffolded `skills/commercial_lease_audit.md` to the standard `.agent/skills/commercial-lease-audit/SKILL.md`.
   - Add this skill to `.agent/skills/CATALOG.md`.
   - Remove the obsolete top-level `skills/` and `.vibe/` directories.

## Phase 2: Build the "XML-First" Muscle (`tools/xml_editor.py`)
1. **Tool Creation**:
   - Scaffold a Python utility `tools/xml_editor.py`.
   - Use the built-in `zipfile` and `xml.etree.ElementTree` libraries to directly manipulate `.docx` files.
   - Implement functions to unzip the `.docx`, locate `word/document.xml`, inject OpenXML tags for native track-changes (`<w:ins>` and `<w:del>`), and re-zip the package.
2. **Integration**:
   - Add a CLI wrapper using `Typer` (already present in the Vibe-Coding stack) so the Legal Engineer agent can invoke it cleanly from the shell.

## Phase 3: Establish the "Ground Truth" Playbook
1. **Playbook Scaffolding**:
   - Create `data/playbooks/commercial_lease_standard.md`.
   - Draft a realistic baseline containing acceptable "Gold Standard" parameters. 
   - Define rules for **Indemnification** (e.g., must contain gross negligence carve-outs) and **Force Majeure** (e.g., explicitly handling pandemics/closures, prohibiting rent abatement).

## Phase 4: The "Adversarial" Loop (`core/auditor.py`)
1. **Orchestration Workflow**:
   - Scaffold `core/auditor.py`.
   - Construct a script that generates a "Handoff Packet" based on the Vibe-Coding ContextManager.
   - Programmatically invoke the **Adversarial Reviewer** agent context. The script will take the output of the Commercial Lease Audit skill and specifically prompt the reviewer to "break" the analysis, looking for hidden cross-references, defined terms (like "Hazardous Materials"), or missing carve-outs.
