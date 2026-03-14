# Gold Standard Playbook: Master Services Agreement

This playbook defines the approved ground truth for drafting, auditing, and redlining Master
Services Agreements within Lex-Kitch.

## 1. Indemnification

**Risk Level**: HIGH  
**Objective**: Limit indemnity to appropriate third-party claims and avoid uncapped liability for the
counterparty's own conduct.

### Acceptable "Gold Standard" Language
> "Each party (the 'Indemnifying Party') shall indemnify, defend, and hold harmless the other party,
> its affiliates, and their respective officers, directors, employees, and agents from and against
> any third-party claims, damages, liabilities, costs, and expenses (including reasonable
> attorneys' fees) to the extent arising out of the Indemnifying Party's gross negligence, willful
> misconduct, or breach of this Agreement; provided, however, that no party shall have any
> indemnification obligation to the extent a claim arises from the gross negligence or willful
> misconduct of the indemnified party."

### Audit Flags (What to look for)
- **One-Sided Indemnity**: The vendor indemnifies broadly while the customer gives no reciprocal
  protection for its own materials, instructions, or misuse.
- **Direct Claim Overreach**: The clause applies to all losses generally instead of limiting the
  remedy to third-party claims.
- **No Fault Carve-Out**: The indemnified party's gross negligence or willful misconduct is not
  carved out.

### Adversarial Review Notes
- Confirm whether IP infringement, data misuse, or personal injury indemnities are carved out
  separately and whether those carve-outs accidentally bypass the liability cap entirely.
- Check who controls defense and settlement rights; unilateral settlement control can create hidden
  commercial exposure.

---

## 2. Limitation of Liability

**Risk Level**: CRITICAL  
**Objective**: Cap aggregate exposure, exclude consequential damages, and narrowly define carve-outs.

### Acceptable "Gold Standard" Language
> "EXCEPT FOR LIABILITY ARISING FROM A PARTY'S GROSS NEGLIGENCE, WILLFUL MISCONDUCT, BREACH OF ITS
> CONFIDENTIALITY OBLIGATIONS, OR INDEMNIFICATION OBLIGATIONS EXPRESSLY SET FORTH IN THIS AGREEMENT,
> NEITHER PARTY SHALL BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, EXEMPLARY, OR
> PUNITIVE DAMAGES, INCLUDING LOST PROFITS, LOST REVENUE, OR LOSS OF GOODWILL, EVEN IF ADVISED OF
> THE POSSIBILITY OF SUCH DAMAGES. EXCEPT FOR THE FOREGOING CARVE-OUTS, EACH PARTY'S AGGREGATE
> LIABILITY ARISING OUT OF OR RELATING TO THIS AGREEMENT SHALL NOT EXCEED THE FEES PAID OR PAYABLE
> UNDER THIS AGREEMENT DURING THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM."

### Audit Flags (What to look for)
- **No Cap**: Liability is uncapped or capped at an open-ended standard such as "all damages."
- **One-Sided Carve-Outs**: The customer receives broad carve-outs while the service provider stays
  capped for the same conduct.
- **Cap Erosion**: Ordinary breach, service-level failures, or payment disputes are carved out of
  the cap without a clear reason.

### Adversarial Review Notes
- Check whether separate order forms, statements of work, or DPA terms override the cap.
- Verify whether indemnity and confidentiality carve-outs are mirrored consistently across the MSA
  and any data-processing or security exhibits.

---

## 3. Confidentiality

**Risk Level**: HIGH  
**Objective**: Preserve mutual confidentiality, standard exclusions, compelled-disclosure process, and
survival obligations without creating perpetual obligations for ordinary business information.

### Acceptable "Gold Standard" Language
> "Each party receiving Confidential Information shall use the same degree of care it uses to
> protect its own confidential information of a similar nature, and in no event less than a
> reasonable degree of care, to prevent unauthorized use, access, or disclosure of the disclosing
> party's Confidential Information. Confidential Information shall not include information that is
> or becomes publicly available without breach of this Agreement, was already known to the receiving
> party without restriction, is rightfully received from a third party without duty of
> confidentiality, or is independently developed without use of the disclosing party's Confidential
> Information. If disclosure is required by law, the receiving party shall, to the extent legally
> permitted, give prompt notice and cooperate in seeking confidential treatment. The obligations in
> this Section shall survive for three (3) years after termination of the Agreement; provided that
> trade secrets shall be protected for so long as they remain trade secrets under applicable law."

### Audit Flags (What to look for)
- **No Mutuality**: Only one party's information is protected.
- **Missing Exclusions**: The clause omits standard carve-outs for public, previously known, or
  independently developed information.
- **No Compelled Disclosure Process**: Required disclosures can occur without notice or cooperation.

### Adversarial Review Notes
- Check whether data-security, privacy, or DPA provisions silently create broader confidentiality
  obligations than the MSA clause.
- Verify whether the survival period conflicts with any trade-secret or IP ownership provisions.
