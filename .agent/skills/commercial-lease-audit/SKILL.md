# Skill: Commercial Lease Audit

## Objective
Audit a commercial lease agreement to identify, extract, and flag high-risk terms within indemnification and force majeure clauses.

## Ground Truth Sources
- `data/playbooks/commercial_lease_standard.md`
- State-specific statutes regarding commercial leases.

## Instructions

### 1. Indemnification Clause Audit
- Locate all indemnification provisions.
- **Identify Risk**: Flag mutual indemnifications that are unbalanced.
- **Identify Risk**: Look for broad duty to defend clauses that lack carve-outs for the indemnified party's own gross negligence or willful misconduct.
- **Action**: Extract the text, specify the risk level (High/Medium/Low), and provide the verified 'Gold Standard' fallback language from the playbook.

### 2. Force Majeure Clause Audit
- Locate the force majeure provision.
- **Identify Risk**: Verify whether pandemics, public health emergencies, or government-mandated closures are explicitly included or excluded.
- **Identify Risk**: Check for rent abatement rights during a force majeure event (typically, rent should NOT be abated, flag if it is).
- **Action**: Extract the text, specify the risk level, and propose the standard firm-approved revision.

### 3. Adversarial Review
- Once the initial audit is complete, switch to an adversarial context.
- Challenge the findings: Did we miss a cross-reference or defined term (e.g., "Hazardous Materials") that affects indemnification?
- Finalize the audit report only after this review.
