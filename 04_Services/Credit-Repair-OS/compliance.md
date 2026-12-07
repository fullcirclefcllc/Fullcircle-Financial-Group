# Credit Repair OS — Compliance Guardrails

> **This is a build guide, not legal advice.** Have a consumer-finance attorney review the agreement, disclosures, billing model and sales process before launch, and for every state where you enroll clients. Credit repair is one of the most heavily enforced consumer services (FTC, CFPB and state AGs).

Each rule below is **built into the system**, so compliance happens by design, not memory.

---

## 1. Credit Repair Organizations Act (CROA, 15 U.S.C. §1679 et seq.)

| Rule | How the OS enforces it |
|---|---|
| **No payment before services are fully performed** | Card collected at enrollment is **not charged**. Invoices are only created by CR-12, which fires only after a round is mailed and documented (`cr-billable-round`). CR-20 alarms if any invoice exists in F1–F3. No "setup", "audit" or "enrollment" fees up front. |
| **Written contract** with: total payment amount, full description of services, estimated time to perform them, any guarantees, and your business name and address | GHL document template **Credit Services Agreement**. The CSM checks all fields before sending. |
| **Required disclosure:** "Consumer Credit File Rights Under State and Federal Law" (statutory text), given **before** the contract is signed, as a **separate document** | It's the first page of the GHL signing packet with its own signature. The signed copy is kept **at least 2 years** (we keep it 5). |
| **3-business-day right to cancel**, with a Notice of Cancellation form | Included in the packet. CR-05 holds the client in **F1 Cancel Window**. No work is performed until it expires. Cancellations in the window → CR-19 full stop. |
| **No untrue or misleading statements;** no advising consumers to make false statements or alter their identity | Scripts and templates never promise deletions or score increases. **Never** CPNs, "new credit identity", or disputing items the client confirms are accurate. Not-a-fit rules are in `pipelines.md`. |
| Consumers **can't waive** CROA rights | No waiver language anywhere in the agreement. |

**Exposure if broken:** actual damages *or the full amount paid*, plus punitive damages and attorney fees, plus class actions. This is why billing is automated.

## 2. Telemarketing Sales Rule (TSR, 16 CFR 310)

If credit repair is **sold over the phone**, the TSR's advance-fee ban generally applies. No fee may be requested or received until the promised results are achieved **and** the client receives a consumer report, issued more than 6 months after the results, showing them. The general-media inbound-call exemption does **not** cover credit repair.

**How the OS is designed (confirm with counsel):**
- The Free Credit Analysis call is **education and diagnosis**. No enrollment, card collection or payment happens on the call.
- Enrollment happens **online**: the client reviews the agreement and disclosures on their own and signs electronically (CR-05).
- Strategist script: "Review the agreement on your own time. You'll have three business days to cancel after you sign."
- **Counsel must confirm** whether your sales flow is within TSR scope. If it is, switch billing to results-based with the 6-month report requirement. That's the most conservative model.

## 3. Fair Credit Reporting Act (FCRA)

- Dispute only information the client **believes is inaccurate, incomplete or unverifiable**, and record the client's reason in the onboarding form (CR-06).
- Every letter is **client-authorized** (agreement + portal). Bureaus may reject disputes they believe a third party submitted without authorization, or that are frivolous.
- Round 2 uses method-of-verification requests and **furnisher disputes (§623)**. Round 3 uses CFPB complaints about documented inaccuracies.
- **Goodwill letters** for accurate late payments are *requests*, never framed as disputes.

## 4. State Laws

Many states have **Credit Services Organization** acts: registration, a surety bond, extra contract terms, longer cancellation periods, or restrictions on who may charge for credit repair.
**Action:** before enrolling anyone from a state, the Billing & Compliance Admin checks it against counsel's state list and stores `client_state_cleared = Yes` (CR-05 can be gated on this field).

## 5. Data Security (FTC Safeguards Rule / GLBA-style)

- Keep a written information-security plan. Limit GHL user permissions: the CSM and Specialist see what they need, billing data is restricted.
- **Never** collect monitoring passwords, full SSNs or ID images by SMS or email. Uploads go through the GHL client portal or the DisputeFox portal only.
- Use 2FA on GHL, DisputeFox, email and Stripe. Offboard team access the same day someone leaves.
- Retention: compliance file (agreement, disclosures, cancellation status, round log, communications) for 5 years. Purge ID images 90 days after offboarding unless law requires otherwise.

## 6. Marketing & Messaging

- No "guaranteed deletions", "+100 points", "remove anything" or "legally erase bad credit."
- Testimonials and results: "Individual result. Results vary and are not typical or guaranteed."
- **Meta:** credit ads fall under Meta's **special ad category (Credit)**, so targeting by age, gender and ZIP code is restricted. Set the category on every credit campaign.
- SMS: A2P 10DLC registration, express consent on every form, STOP honored (TCPA).
- Run all credit content through the FCFG compliance gate before it ships.

## 7. Compliance File Checklist (per client, audited monthly by Billing & Compliance Admin)

- [ ] Signed CROA disclosure (signed before the agreement; check timestamps)
- [ ] Signed agreement with all required terms
- [ ] Notice of Cancellation provided; cancel-window end date recorded
- [ ] State cleared
- [ ] Client's dispute reasons on file (onboarding form)
- [ ] Every invoice dated **after** its round's mail date
- [ ] Partner-sharing consent (if referred by a partner)
- [ ] All complaints logged with resolution
