# Skill: MSA Audit

## Objective
Audit a Master Services Agreement to identify, extract, and flag high-risk language in
indemnification, limitation of liability, and confidentiality clauses.

## Ground Truth Sources
- `data/playbooks/msa_standard.md`
- Governing-law-specific statutes or case-law constraints if the MSA departs from the approved
  fallback language.

## Instructions

### 1. Indemnification Audit
- Locate all indemnification, defense, and hold harmless provisions.
- **Identify Risk**: Flag one-sided indemnities, indemnities that cover direct claims instead of
  third-party claims, and clauses with no carve-out for the indemnified party's gross negligence or
  willful misconduct.
- **Action**: Extract the problematic language, assign a risk level, and provide the verified
  fallback language from the MSA playbook.

### 2. Limitation of Liability Audit
- Locate the limitation of liability clause and any order-form or exhibit language that could
  override it.
- **Identify Risk**: Flag uncapped liability, cap erosion through broad carve-outs, and one-sided
  carve-outs that materially favor the counterparty.
- **Action**: Extract the text, assign a risk level, and provide the approved cap and damages
  framework from the playbook.

### 3. Confidentiality Audit
- Locate the confidentiality clause and any related privacy, security, or data-use provisions.
- **Identify Risk**: Flag non-mutual confidentiality, missing standard exclusions, absent
  compelled-disclosure process, or survival obligations that are inconsistent with trade-secret
  treatment.
- **Action**: Extract the clause, assign a risk level, and provide the verified fallback language
  from the playbook.

### 4. Adversarial Review
- Before finalizing the audit, switch into adversarial review mode.
- Challenge whether related documents or exhibits silently override the MSA clause set, especially:
  - DPAs or security exhibits affecting confidentiality obligations
  - Statements of work or order forms affecting liability caps
  - IP or service-specific indemnities that bypass fault carve-outs
- Finalize the audit only after cross-reference checks are complete.
