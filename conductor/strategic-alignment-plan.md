# Lex-Kitch Strategic Alignment Plan

## Objective
Upgrade Lex-Kitch to support Contextual Tone-Matching and Cross-Document Data Integrity. This transitions the framework from 'Atomic Redlines' to 'Systemic Consistency'.

## Phase 1: Global Project Context
1. **Initialize `data/projects/master_deal_sheet.json`**:
   - Create the JSON file to act as the 'Single Source of Truth' for the current transaction (e.g., `tenant_legal_name`, `rent_commencement_date`, `security_deposit_amount`, `monthly_rent_amount`).
2. **Update `.agent/AGENTS.md`**:
   - Modify the **Senior Partner (Navigator)** persona to require a mandatory 'Context Sync' step, requiring ingestion of the master deal sheet before proposing redlines.

## Phase 2: Linguistic Mimicry
1. **Create `.agent/skills/linguistic-mimic/SKILL.md`**:
   - Implement the skill instructing the agent to analyze syntax (Shall/Will, Lessor/Landlord, Section/Paragraph) and adaptively draft 'Gold Standard' clauses to match the document's existing terminology while preserving legal substance.
2. **Update `.agent/skills/CATALOG.md`**:
   - Register the new `linguistic-mimic` skill.

## Phase 3: Integrity Cross-Check
1. **Update `core/auditor.py`**:
   - Modify the script to read the `master_deal_sheet.json`.
   - Update the generated Handoff Packet to include the deal sheet data.
   - Instruct the **Adversarial Reviewer** to validate data in the audit results against the master deal sheet, flagging any 'Critical Data Mismatch' (e.g., rent amount discrepancies).

## Phase 4: Test Scaffold
1. **Create Test Document**:
   - Scaffold `data/test_samples/mimic_lease.docx` or `.md` where the lease uses "Owner", "will", and lists incorrect deal terms (e.g., rent amount $5,000 instead of $5,500, incorrect commencement date).
2. **Execute Validation Run**:
   - Simulate a run demonstrating how the Legal Engineer applies Linguistic Mimicry (changing "Owner" to "Landlord" globally, or adapting playbooks) and how the Adversarial Reviewer catches the data mismatches against the master deal sheet.