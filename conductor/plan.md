# Lex-Kitch Transformation Plan

## Objective
Transform the current repository into an agentic legal-engineering framework ("Lex-Kitch") that focuses on rigorous data governance and verification for legal document creation.

## Changes
1. **Redefine System Identity:**
   - Create `.vibe/instructions.md` outlining the "Legal Engineering Specialist" persona.
   - Add core philosophy: assembling verified legal logic rather than generating text.

2. **Establish Engineering Guardrails:**
   - Add specific rules to `.vibe/instructions.md`:
     - **Zero-Trust Drafting**: Cross-reference generated clauses against `data/` directory.
     - **XML-First**: Use tools that manipulate Word XML directly.
     - **Adversarial Review**: Mandate secondary critique for all drafts.

3. **Structural Reorganization:**
   - Create new directories: `skills/`, `tools/`, `core/`, and `data/` (or verify it exists).

4. **Scaffold the First Task:**
   - Create `skills/commercial_lease_audit.md` defining the logic for extracting and flagging high-risk terms in indemnification and force majeure clauses.

## Verification
- Verify the existence of the newly created directories.
- Verify the contents of `.vibe/instructions.md` and `skills/commercial_lease_audit.md`.
