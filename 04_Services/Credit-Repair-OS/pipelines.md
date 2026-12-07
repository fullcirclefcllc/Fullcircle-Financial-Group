# Credit Repair Pipelines

Two pipelines: **Sales** (lead → enrolled) and **Fulfillment** (enrolled → graduated). Every stage change fires automation (see `workflows.md`). Rule: **move the card the same day something happens.**

---

## Pipeline 1 — CR Sales

| # | Stage | Enters when | Exit criteria | Owner | Automation |
|---|---|---|---|---|---|
| S1 | **New Lead** | Form, DM keyword, partner referral, webinar, $7 buyer | First touch made | Auto → Strategist | CR-01 |
| S2 | **Contacted / Nurturing** | Touched, no booking yet | Analysis booked | CSM | CR-01, CR-04 |
| S3 | **Analysis Booked** | Calendar booking (Free Credit Analysis) | Monitoring report pulled + call held | Strategist | CR-02 |
| S4 | **No-Show** | Marked no-show | Rebooked or 14 days pass → Nurture | CSM | CR-03 |
| S5 | **Analysis Held – Deciding** | Call done, not enrolled | Agreement sent or lost | Strategist | CR-04 |
| S6 | **Agreement Sent** | Contract + disclosures sent | Signed → Fulfillment F1 | Auto | CR-05 |
| S7 | **Lost / Not a Fit** | Declined, unqualified, or 30 days cold | Long-term nurture | — | CR-22 |

**Not a fit:** active bankruptcy (refer to attorney), wants to dispute *accurate* items or wants a "new credit identity" (decline; never offer CPNs), or only needs business funding (route to the Business Credit SOP).

---

## Pipeline 2 — CR Fulfillment

| # | Stage | Enters when | Exit criteria | Owner | SLA | Automation |
|---|---|---|---|---|---|---|
| F1 | **Signed – Cancel Window** | Agreement + CROA disclosures signed | 3 business days pass with no cancellation | Auto | — | CR-05 |
| F2 | **Onboarding – Docs** | Cancel window closed | ID, proof of address, monitoring active, onboarding form done | CSM | ≤ 5 days | CR-06, CR-07 |
| F3 | **Audit & Strategy** | Docs complete; report imported into DisputeFox | Audit done + strategy reviewed with client | Dispute Specialist | ≤ 3 days | CR-08 |
| F4 | **Round 1 – Sent** | R1 letters mailed (personal info, inquiries, negatives) | Results due date reached | Dispute Specialist | Mail ≤ 2 days after F3 | CR-09, CR-12 |
| F5 | **Awaiting Results** | Day 35 after round mailed | Updated report/letters uploaded | CSM | — | CR-10, CR-14 |
| F6 | **Results Logged** | Specialist imports results in DisputeFox | Next round strategy chosen | Dispute Specialist | ≤ 48 hrs | CR-11 |
| F7 | **Round 2 – Sent** | Method-of-verification / furnisher disputes mailed | Day 35 → F5 | Dispute Specialist | ≤ 5 days after F6 | CR-09, CR-12 |
| F8 | **Round 3+ – Escalation** | CFPB complaints, furnisher escalations, 2nd MOV | Day 35 → F5 (loop) | Dispute Specialist | — | CR-09, CR-12 |
| F9 | **ChexSystems / EWS Track** *(tag, runs in parallel)* | Banking report issues | Resolved | Dispute Specialist | — | tag `track-chex` |
| F10 | **On Hold** | Client non-responsive, payment failed twice, or client request | Issue resolved → back to prior stage | CSM / Billing | — | CR-13, CR-14 |
| F11 | **Goal Review** | Goal score/deletions reached, or 6 rounds done | Graduate or extend | Strategist | — | CR-16 |
| F12 | **Graduated** | Client goal met, results report delivered | Upsell / maintenance | CSM | — | CR-16, CR-17 |
| F13 | **Maintenance / Expand** | Moved to business credit, funding, mortgage, monitoring | — | Strategist | — | CR-17, CR-18 |
| F14 | **Cancelled** | Client cancels or is terminated | Offboarding done | Billing | ≤ 2 days | CR-19 |

**Round cadence:** mail → bureaus generally have 30 days to investigate (up to 45 in some cases) → set results due at **day 35** → log results → mail the next round within 5 days. That's about one round every 40 days, or 6 rounds in about 8 months max.

**Round strategy (default; the specialist adjusts per file):**
1. **R1:** personal-information cleanup (old names, addresses, employers), unauthorized hard inquiries, inaccurate or unverifiable negative items, sent to all 3 bureaus
2. **R2:** method-of-verification requests on verified items, plus direct disputes to furnishers (FCRA §623)
3. **R3:** CFPB complaints on items with documented inaccuracies, plus escalation letters
4. **R4+:** targeted follow-ups, goodwill letters for accurate lates (requests, not disputes), creditor negotiation referrals
