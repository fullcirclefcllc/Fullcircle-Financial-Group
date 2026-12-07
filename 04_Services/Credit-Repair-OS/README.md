# Credit Repair OS — FullCircle Financial Group
### The backend that runs credit repair from lead to graduation, with no manual chasing

**Stack:** GoHighLevel (CRM, pipelines, automations, portal, billing) + **DisputeFox** (letters, rounds, CFPB/ChexSystems) + a credit monitoring provider (IdentityIQ / SmartCredit / MyScoreIQ, whichever DisputeFox imports from) + Stripe (via GHL Payments).

**Principle:** Systems before sales. Automation over manual work. Roles, not "help."
GHL is the brain: every step is a **pipeline stage change** or a **tag**, and automations fire from that. DisputeFox is the workshop: letters get built and tracked there. One click from the team in GHL moves the client, and the client, billing and tasks all update by themselves.

---

## The System Map

```
ACQUIRE ──────────► CONVERT ────────────► ONBOARD ─────────► FULFILL (30–45 day rounds) ─────────► GRADUATE ──► EXPAND
Ads / DMs /         Free Credit           Agreement + CROA    Audit → R1 → results → R2 → results     Goal met     Business credit
Partners (Rize) /   Analysis call         disclosures         → R3 (CFPB/escalation) → R4+ …          Results      Funding readiness
$7 buyers /         (monitoring report    3-business-day      ChexSystems / EWS track in parallel     report       Mortgage handoff
Webinar             pulled before call)   cancel window       Monthly progress report                 Review +     Foundation / PPA
                                          Docs + monitoring   Billing AFTER each round is performed   referral     Architect's Circle
```

Visual version: [`system-map.html`](system-map.html)

## Files

| File | What it covers |
|---|---|
| [`pipelines.md`](pipelines.md) | Sales pipeline (7 stages) + Fulfillment pipeline (14 stages), entry/exit rules, owners |
| [`workflows.md`](workflows.md) | 22 GHL workflows: trigger, filters, steps, timing, tags |
| [`sops.md`](sops.md) | Step-by-step processes by role, incl. the DisputeFox round SOP and SLAs |
| [`compliance.md`](compliance.md) | CROA / TSR / FCRA / state rules turned into system guardrails. **Read before launch.** |
| [`message-templates.md`](message-templates.md) | Every client email/SMS: onboarding, round updates, wins, billing, graduation |
| [`ghl-import-credit-repair.csv`](ghl-import-credit-repair.csv) | Tags, custom fields, pipeline stages, workflows to key into GHL |
| [`system-map.html`](system-map.html) | Branded one-page visual of the whole OS (for training and for selling) |
| [`ghl-builder-brief.md`](ghl-builder-brief.md) | Hand-off for a GHL builder: job post, scope (backend + ads funnel), 20 acceptance tests, 5 milestone payments |
| [`funnel/meta-launch-sheet.md`](funnel/meta-launch-sheet.md) | Meta campaign launch sheet: names, exact settings, UTMs, ad matrix, kill/scale rules, weekly log |

---

## Roles (clear responsibilities, not "help")

| Role | Owns | Daily KPIs | Who today |
|---|---|---|---|
| **Credit Strategist (Sales)** | Free Credit Analysis calls, enrollment, partner relationships | Calls held, enrollment % | Breyon |
| **Client Success Manager (CSM)** | Onboarding, docs, client comms, monthly reports, retention | Onboarding ≤ 5 days, response ≤ 4 business hrs | VA / Ops hire #1 |
| **Dispute Specialist** | DisputeFox audits, rounds, results import, CFPB/ChexSystems | Rounds sent on time %, results logged ≤ 48 hrs | DisputeFox operator (VA or outsourced) |
| **Billing & Compliance Admin** | Invoices after services performed, dunning, cancellations, file audits | Collection %, compliance file completeness | VA (part-time) |
| **AutomationEngineer (AI)** | Workflows, reminders, report generation, data hygiene | Workflow error rate | Virtual ops agent |

Until you hire, Breyon covers Strategist + QA, and one VA covers CSM + Billing. The Dispute Specialist role is the first one to outsource or hire, because it holds the most fulfillment hours.

## Service Tiers (recommended; confirm pricing)

| Tier | Who | Scope | Billing (in arrears, see compliance) |
|---|---|---|---|
| **Credit Restore** | Individuals | 3-bureau disputes, personal info cleanup, inquiries, up to 6 rounds | First-work fee after Round 1 is mailed and documented, then monthly after each completed round |
| **Credit Restore + Couples** | Spouses / partners | Two files | Same, discounted second file |
| **Mortgage-Ready Track** | Rize Mortgage / partner referrals | Restore + lender-targeted goal + partner status updates | Same |
| **Credit → Capital** | Business owners | Restore + Business Credit System (90-day) | Restore in arrears; business credit is a separate service agreement |

Existing price anchors: Credit Repair $750+, Personal Credit Optimization $750+.

## Weekly Scorecard (Friday)

| Metric | Target |
|---|---|
| Speed to lead (first touch) | < 5 min |
| Analysis show rate | 70%+ |
| Analysis → enrolled | 40%+ |
| Signed → Round 1 mailed | ≤ 7 days (after cancel window) |
| Rounds sent on schedule | 95%+ |
| Results logged within 48 hrs of upload | 95%+ |
| Avg deletions per client by Round 3 | Track (no promises externally) |
| Monthly churn | < 8% |
| Collection rate | 95%+ |
| Graduates → upsell / referral | 30%+ |
| Compliance file completeness | 100% |

## 10-Day Build Order

| Day | Build |
|---|---|
| 1 | Have counsel review `compliance.md`, finalize the agreement + disclosures, state registration/bond check |
| 2 | GHL: custom fields, tags, two pipelines from the CSV |
| 3 | Agreement as a GHL document/contract with e-signature, plus CROA disclosure + cancellation form |
| 4 | Onboarding form + document upload (client portal) + monitoring affiliate link |
| 5 | Workflows CR-01 to CR-08 (acquire → onboard) |
| 6 | Workflows CR-09 to CR-15 (rounds, results, billing) |
| 7 | Workflows CR-16 to CR-22 (graduation, partners, retention, ops) |
| 8 | DisputeFox ↔ GHL link (Zapier/webhook if your plan supports it; otherwise the one-click stage-change SOP) |
| 9 | Test with 2 internal "clients" end to end, through Round 2 and a billing cycle |
| 10 | Go live. Save the GHL Snapshot "Credit Repair OS v1.0" (see `07_Operations/academy-crm-os-playbook.md`) |

Once it's snapshotted, this OS is also sellable: other credit repair owners pay for systems, automation and roles, and that's the same pitch as the "Comment SYSTEM" ad.
