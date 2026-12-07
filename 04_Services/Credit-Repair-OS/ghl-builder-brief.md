# GHL Builder Brief: Credit Repair OS v1.0
**Client:** FullCircle Financial Group · **Owner/approver:** Breyon Miller
**Platform:** GoHighLevel (Agency Pro), sub-account "FCOS Master" · **Fulfillment software:** DisputeFox
**Timeline:** 12 business days (backend 10 + ads funnel 2) · **Budget:** fixed price, paid by milestone (below)

---

## 1. Job Post (copy into Upwork or Fiverr)

> **GoHighLevel Expert: Build a Complete Credit Repair Backend (Pipelines + 22 Workflows), Fixed Price**
>
> We're a financial services firm with a fully documented credit repair operating system: pipelines, 22 workflow specs, message copy, custom fields and SOPs. Everything is written. We need an experienced GHL builder to implement it exactly in our sub-account, test it end to end and hand it over as a Snapshot.
>
> **Must have:**
> - 3+ GHL builds with complex workflows (wait-until-date, if/else branches, date math, tag triggers, payments/invoices)
> - Experience with GHL Documents & Contracts, the Client Portal and GHL Payments (Stripe)
> - GHL Funnels/Surveys and Meta Pixel + Conversions API connected through GHL (events verified in Events Manager)
> - Bonus: Zapier/webhook experience (DisputeFox), and A2P 10DLC setup
>
> **To apply:** share 2 workflow screenshots from past builds and answer in one line: *"How would you calculate a date 3 business days after a contract is signed in GHL?"*
>
> Fixed price, milestone-based. Specs provided after the NDA.

**Screening:** pick the person who answers the date question concretely (custom field + date math + weekend handling, or an equivalent approach). Do a 15-minute video call before hiring.

---

## 2. Scope (what the builder delivers)

Source of truth: the files in `04_Services/Credit-Repair-OS/`. Build exactly as specified. Raise questions instead of improvising.

| # | Deliverable | Spec file |
|---|---|---|
| D1 | ~40 custom fields and 2 pipelines (CR Sales: 7 stages, CR Fulfillment: 14 stages) | `ghl-import-credit-repair.csv` |
| D2 | Calendars: Free Credit Analysis (30 min), Goal Review (15 min) | CSV + `workflows.md` CR-02 |
| D3 | Forms: Credit Onboarding (with file uploads + partner consent), Client Concern | CSV + `workflows.md` CR-06, CR-21 |
| D4 | Documents & Contracts: signing packet (disclosure → agreement → notice of cancellation). **Legal text is provided by FCFG; the builder only sets it up.** | `compliance.md` §1 |
| D5 | Client Portal set up for document uploads | `sops.md` SOP-3 |
| D6 | Workflows CR-01 to CR-22 in folder "Credit Repair OS", with all message copy loaded | `workflows.md` + `message-templates.md` |
| D7 | DisputeFox → GHL: Zapier/webhook for `cr-round-sent` and `cr-results-logged` **if** DisputeFox supports it; otherwise a 1-page "manual tag" guide for the specialist | `workflows.md` header |
| D8 | Internal dashboard: pipeline counts per stage + the Friday scorecard metrics GHL can report on | `README.md` scorecard |
| D9 | Test contacts run end to end (see acceptance tests) + a Loom walkthrough (≤ 20 min) of every workflow | §3 |
| D10 | Snapshot "Credit Repair OS v1.0" saved + a change log | `README.md` |
| D11 | **Ads funnel pages in GHL Funnels:** rebuild `funnel/credit-analysis.html` (4-question survey with both disqualify branches → contact step → calendar embed) and `funnel/thank-you.html`, on FCFG's domain, mobile-first, brand colors/fonts | `funnel/*.html` + `07_Operations/ads-to-appointments-playbook.md` §2 |
| D12 | **Attribution:** hidden fields capture `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `fbclid` into contact custom fields (first-touch, never overwritten) + `lead_source` set to "Meta Ads" | `funnel/meta-launch-sheet.md` §4 |
| D13 | **Meta Pixel + Conversions API** connected in GHL. Events: `Lead` (survey submit), `Schedule` (booking), `CompleteRegistration` (marked showed, from workflow), `Purchase` (first paid invoice, value = amount). Each event deduplicated (browser + server share an event ID) | playbook §3 |
| D14 | **Ads reporting:** dashboard widgets for leads, booked, showed, enrolled by `utm_campaign` and `utm_content` (so Breyon sees cost per booked call per creative) | `funnel/meta-launch-sheet.md` §6 |

**Out of scope:** writing legal text, A2P approval timelines (the builder submits; the carrier approves), DisputeFox account configuration, **buying or managing ad campaigns** (Breyon launches ads from the launch sheet), main website pages.

---

## 3. Acceptance Tests (each milestone is paid only when its tests pass on a Loom recording)

| ID | Test | Pass means |
|---|---|---|
| T1 | Submit the analysis form | Opportunity in S1 · SMS + email within 60 sec · call task created at 10 min |
| T2 | Book an analysis, then mark no-show | Moves S3 → S4 · no-show SMS fires · rebooking returns it to S3 |
| T3 | Apply `cr-send-agreement` and sign | Packet arrives in order (disclosure signed before agreement) · `cancel_window_end` = signed date + 3 **business** days (test a Friday signing → Wednesday) · card moves to F1 |
| T4 | Cancel in the window | Moves to F14 · confirmation message · **no invoice exists** |
| T5 | Let the window expire | Auto-moves to F2 the next business day · onboarding sequence starts |
| T6 | Upload only the ID | Reminder lists exactly the missing items (proof of address, monitoring) |
| T7 | Complete docs | `cr-docs-complete` → F3 · specialist task created |
| T8 | Apply `cr-round-sent` | `round_number` +1 · dates set (+35 days) · correct round stage · client message · **invoice created only now** |
| T9 | Fail a payment | Dunning sequence · Day 7 → On Hold with `stage_before_hold` saved · paying restores the prior stage |
| T10 | Apply `cr-results-logged` with deletions > 0 | Win message · first-win review request · next-round task |
| T11 | Set the current score ≥ goal | Moves to F11 · goal review task · graduating triggers the results report, review request, referral invite and expansion offer by goal |
| T12 | Partner-referred contact **without** consent | **No** partner email sends. With consent: milestone-only email. |
| T13 | Inbound SMS containing "refund" | Escalation tag · Breyon alerted · auto-acknowledgment |
| T14 | Manually create an invoice while in F2 | SLA Watchdog compliance alarm fires the next morning |
| T15 | Load the snapshot into a blank sub-account | All fields, pipelines, forms, calendars, workflows and documents present |
| T16 | Survey: answer "Yes" to active bankruptcy, then separately "No" to steady income | BK → attorney referral message, **no calendar shown**. No income → nurture + $7 Playbook (CR-22). Neither path enters S1 |
| T17 | Open the page with `?utm_source=meta&utm_medium=paid&utm_campaign=CR_Leads_Test&utm_content=AdA&fbclid=test123`, complete survey | All 5 values stored on the contact · a second visit with different UTMs does **not** overwrite them |
| T18 | Submit survey, then book | `Lead` then `Schedule` show in Events Manager → Test Events as **Browser + Server, deduplicated** (not counted twice) |
| T19 | Mark the test appointment Showed, then pay a $1 test invoice | `CompleteRegistration` fires · `Purchase` fires with value 1.00 USD · refund the $1 |
| T20 | Load both pages on a phone (Loom on mobile) | Survey usable with one thumb · page loads in < 3 sec · calendar fits without sideways scrolling |

---

## 4. Milestones & Payment

| Milestone | Includes | Days | % of fee |
|---|---|---|---|
| M1 Foundation | D1–D5 · tests T1–T3 | 1–4 | 20% |
| M2 Sales + Onboarding automations | CR-01 → CR-08 · tests T4–T7 | 5–6 | 20% |
| M3 Round engine + billing | CR-09 → CR-15 · tests T8–T10, T14 | 7–8 | 20% |
| M4 Graduation, ops, handoff | CR-16 → CR-22 · D7–D10 · tests T11–T13, T15 | 9–10 | 20% |
| M5 Ads funnel + tracking | D11–D14 · tests T16–T20 · snapshot re-saved as v1.1 | 11–12 | 20% |

Typical fixed-price range for this scope: **$1,000–$2,750** (backend $750–$2,000 + ads funnel $250–$750). Paying through platform escrow per milestone is recommended. **Don't launch ads until M5 passes**: without T18, Meta optimizes blind.

---

## 5. Access & Security Rules for the Builder

- Access via a **GHL user account limited to the FCOS Master sub-account**. Never share the agency owner login.
- Use **test contacts only** (fake names, your own phone/email). No real client data until go-live.
- Builder must sign an NDA and confirmation of data handling before receiving specs.
- No access to DisputeFox client data. For Zapier, the builder configures it and Breyon authenticates the DisputeFox connection himself.
- Remove the builder's access (GHL user + Meta dataset partner) the day M5 is approved. Rotate any API keys they touched.

---

## 6. Breyon's Checklist (owner side)

- [ ] Attorney-approved agreement, disclosure and cancellation notice ready by Day 3 (blocks D4 and T3)
- [ ] Stripe connected in GHL · phone number purchased · A2P 10DLC submitted
- [ ] Monitoring affiliate link (IdentityIQ / SmartCredit / MyScoreIQ) for message templates
- [ ] DisputeFox: confirm Zapier/webhook availability with their support
- [ ] Review each milestone's Loom within 24 hours (keeps the 10-day timeline)
- [ ] After M4: migrate current credit clients into their real stages, then go live
- [ ] Before M5: Meta Business Manager + ad account, domain verified, give the builder **Partner access to the dataset (pixel) only**, not the ad account
- [ ] After M5: launch campaigns from `funnel/meta-launch-sheet.md`

---

## 7. After Go-Live (optional Phase 2 for the same builder)

Phase 2 uses this same brief format with the webinar files and `07_Operations/academy-crm-os-playbook.md`:
1. Webinar funnel + Accelerator order form + email/SMS sequences (`05_Templates-and-Proposals/webinar-funnel/`)
2. Comment-to-DM automations (STRUCTURE / SYSTEM)
3. Academy in GHL Memberships with offers and access workflows
4. Combined snapshot: **FCOS v1.0**
