# Credit Repair OS — GHL Workflows (CR-01 → CR-22)

**Where:** GHL → Automation → Workflows. Folder: `Credit Repair OS`.
**Naming:** `CR-## | Name`. Message copy lives in `message-templates.md` (IDs like `M-ONB-1`).
**Rule:** humans change stages and tags; workflows do everything else. Every workflow ends by removing its own "pending" tag so contacts never get stuck.

**DisputeFox link:** if your DisputeFox plan offers Zapier or webhooks, map *Round sent* → GHL tag `cr-round-sent` and *Results imported* → tag `cr-results-logged`. If not, the Dispute Specialist applies those tags in GHL (1 click). Both paths trigger the same workflows below.

---

## ACQUIRE & CONVERT

### CR-01 | Speed to Lead
- **Trigger:** form submitted (Credit Analysis form, website intake), IG/FB comment keyword `CREDIT`, tag `source-partner-referral`, or contact created with tag `interest-credit`
- **Steps:**
  1. Create/update opportunity → **CR Sales: New Lead**. Set `lead_source`.
  2. **Instant** SMS `M-LEAD-1` + email `M-LEAD-1E` with the booking link
  3. Internal notification to Strategist (push + SMS) if business hours
  4. Wait 10 min → if no booking: create task "Call new lead" (due 1 hr)
  5. Wait 1 day → if no booking: SMS `M-LEAD-2` → move **Contacted / Nurturing**
  6. Day 3 email `M-LEAD-3` (education: "what can and can't be disputed")
  7. Day 6 SMS `M-LEAD-4` (last touch) → if still nothing, go to CR-22 nurture
- **Exit:** appointment booked (goal event) → CR-02

### CR-02 | Free Credit Analysis Booked
- **Trigger:** appointment booked on calendar `Free Credit Analysis`
- **Steps:**
  1. Move → **Analysis Booked**. Add tag `cr-analysis-booked`.
  2. Confirmation SMS + email `M-APPT-1` **with the monitoring signup link**: "Pull your 3-bureau report before the call"
  3. Wait until 24 hrs before: if `monitoring_active` ≠ Yes → SMS `M-APPT-2` (report reminder)
  4. 24 hr + 1 hr reminders `M-APPT-3`, `M-APPT-4`
  5. 2 hrs before: task to Strategist "Review report for [name]"
- **Exit:** status showed → CR-04 check / no-show → CR-03

### CR-03 | No-Show Recovery
- **Trigger:** appointment status = no-show
- **Steps:** move → **No-Show** · SMS `M-NS-1` (5 min after) · Day 1 email `M-NS-2` · Day 3 SMS `M-NS-3` · Day 14 → Nurture (CR-22)
- **Exit:** rebooked → CR-02

### CR-04 | Analysis Held – Not Yet Enrolled
- **Trigger:** appointment status = showed AND tag `cr-enrolled` absent after 2 hrs
- **Steps:**
  1. Move → **Analysis Held – Deciding**
  2. If Strategist logged `next_step = send agreement` → go to CR-05
  3. Else: Day 0 recap email `M-FU-1` (their goal + the plan + the enrollment link) · Day 2 SMS `M-FU-2` · Day 5 email `M-FU-3` (case study, "results vary") · Day 10 SMS `M-FU-4` · Day 30 → **Lost** + CR-22
- **Note:** no payment is taken on the call (see `compliance.md`, TSR).

### CR-05 | Agreement → Signature → Cancellation Window
- **Trigger:** tag `cr-send-agreement` added (Strategist, or the client completing online enrollment)
- **Steps:**
  1. Send GHL document: **Credit Services Agreement** + **Consumer Credit File Rights disclosure** + **Notice of Cancellation** form. Move → **Agreement Sent**.
  2. Reminders if unsigned: 4 hrs SMS `M-AGR-1`, Day 1 email, Day 3 SMS, Day 7 → task to Strategist
  3. On **document signed**: tag `cr-enrolled`, set `agreement_signed_date` = today, `cancel_window_end` = signed + 3 business days (calculate with a Date/Math action; skip weekends and holidays)
  4. Move → **Fulfillment F1: Signed – Cancel Window**. Remove from CR-04.
  5. Email `M-AGR-2` (welcome + signed copies + cancellation rights restated)
  6. **Wait until** `cancel_window_end` + 1 day → if tag `cr-cancel-requested` absent → move **F2 Onboarding**, start CR-06
- **Guardrail:** no work is performed and no invoice is created in F1.

---

## ONBOARD

### CR-06 | Onboarding – Docs & Portal
- **Trigger:** stage = **F2 Onboarding – Docs**
- **Steps:**
  1. Send client-portal invite + onboarding form `M-ONB-1`: goal (mortgage, auto, business funding, general), target date, accounts they believe are inaccurate (and why), past addresses and names, ChexSystems issues (Y/N)
  2. Request uploads: government ID, proof of address (utility bill or bank statement ≤ 60 days), and SSN document if required by your DisputeFox letter setup
  3. Create task CSM: "Welcome call (15 min)" due 1 day
  4. Reminders for anything missing: Day 1, 2, 4 SMS `M-ONB-2` (lists the specific missing items using conditional branches on `doc_id_received`, `doc_poa_received`, `monitoring_active`)
  5. Day 5 incomplete → task CSM "Call to unblock" + tag `cr-docs-stalled`
  6. When all three checkboxes = Yes → tag `cr-docs-complete`, move **F3 Audit & Strategy**, SMS `M-ONB-3` ("You're fully onboarded")
- **Owner fields:** CSM checks the boxes after verifying the uploads are legible and current.

### CR-07 | Monitoring Guardian
- **Trigger:** tag `cr-monitoring-lapsed` (set by CSM or DisputeFox import failure) OR monthly date check on `monitoring_renewal_date`
- **Steps:** SMS + email `M-MON-1` (reactivate, with link) · Day 2 reminder · Day 5 → **On Hold** (CR-14 logic) + task CSM
- **Why:** no active monitoring means no updated reports, which means no results to log. This is the #1 cause of stalled files.
- **Security:** never ask clients to text or email monitoring passwords. They enter credentials directly in the DisputeFox client portal.

### CR-08 | Audit & Strategy Delivered
- **Trigger:** stage = **F3 Audit & Strategy**
- **Steps:**
  1. Task Dispute Specialist: "Import report into DisputeFox, run audit, choose R1 items" (due 2 days)
  2. When tag `cr-audit-done` is applied: record `score_start_eq`, `score_start_ex`, `score_start_tu` and `items_negative_start`
  3. Email `M-AUD-1`: their audit summary (Loom walkthrough link field `audit_video_url`), the plan, and what happens next
  4. Task: Specialist mails R1 within 2 business days → applying tag `cr-round-sent` triggers CR-09

---

## FULFILL (the round engine)

### CR-09 | Round Sent
- **Trigger:** tag `cr-round-sent` added
- **Steps:**
  1. `round_number` = round_number + 1. `round_sent_date` = today. `results_due_date` = today + 35 days.
  2. Move to **F4 Round 1 – Sent**, **F7 Round 2 – Sent** or **F8 Round 3+** (branch on `round_number`)
  3. SMS + email `M-RND-1` ("Round {{round_number}} is in the mail. Here's what happens next and what to watch for in your mailbox.")
  4. Tag `cr-billable-round` → CR-12 (billing after services performed)
  5. Remove tag `cr-round-sent`
  6. **Wait until** `results_due_date` - 5 days → SMS `M-RND-2` ("Bureau letters arriving? Upload them in your portal")
  7. **Wait until** `results_due_date` → move **F5 Awaiting Results** → CR-10

### CR-10 | Results Collection
- **Trigger:** stage = **F5 Awaiting Results**
- **Steps:**
  1. SMS + email `M-RES-1`: refresh monitoring, upload any bureau letters
  2. Task Dispute Specialist: "Pull refreshed report in DisputeFox, import results" (due 2 days)
  3. If no upload/refresh in 3 days → `M-RES-2` · Day 7 → task CSM call · Day 14 → CR-14 (non-responsive)
- **Exit:** tag `cr-results-logged` → CR-11

### CR-11 | Results Logged → Wins & Next Round
- **Trigger:** tag `cr-results-logged`
- **Steps:**
  1. Specialist has updated `items_deleted_this_round`, `items_deleted_total`, `items_updated_total` and current scores
  2. Move → **F6 Results Logged**
  3. **If** `items_deleted_this_round` > 0 → SMS + email `M-WIN-1` (celebrate, specific counts) · if it's the client's first win → wait 1 day → review request `M-REV-1`
  4. **Else** → `M-RES-3` (explain verified items and the next-round escalation; set expectations, no promises)
  5. **If** goal reached (`score_current_mid` ≥ `goal_score`) **or** `round_number` ≥ 6 → move **F11 Goal Review** → CR-16
  6. Else task Specialist: "Mail Round {{round_number+1}}" (due 5 days) → apply `cr-round-sent` → loop CR-09
  7. **If** tag `partner-referral-mortgage` → CR-18 partner update
  8. Remove `cr-results-logged`

### CR-12 | Billing After Services Performed
- **Trigger:** tag `cr-billable-round` (applied by CR-09 only after letters are mailed and documented in DisputeFox)
- **Steps:**
  1. **If** `round_number` = 1 → create invoice **First Work Fee** (amount from `billing_plan`). Else → **Monthly Service Fee**.
  2. Charge the card on file through GHL Payments (card collected at enrollment, **not charged** until this point) or send a payment link
  3. Success → tag `cr-paid-round-{{round_number}}`, receipt email `M-BIL-1`
  4. Failure → CR-13 dunning
  5. Remove `cr-billable-round`
- **Guardrail:** never create an invoice in F1–F3. See `compliance.md`.

### CR-13 | Failed Payment (Dunning)
- **Trigger:** payment failed / invoice overdue
- **Steps:** SMS `M-BIL-2` (update-card link) · retry Day 3 · email `M-BIL-3` Day 3 · SMS Day 5 · Day 7 second failure → move **On Hold** + tag `cr-hold-billing` + task Billing Admin call · Day 21 unresolved → Strategist decision: payment plan or cancel (CR-19)
- **Resume:** payment succeeds → remove hold, return to prior stage (store it in `stage_before_hold`)

### CR-14 | Non-Responsive / On Hold
- **Trigger:** tag `cr-nonresponsive` OR stage = **On Hold**
- **Steps:** `M-HOLD-1` · Day 3 call task · Day 7 `M-HOLD-2` · Day 14 `M-HOLD-3` ("We've paused your file. Reply to restart.") · Day 30 → Strategist review: cancel or keep paused. **Billing pauses automatically while on hold** (no `cr-billable-round` can fire).

### CR-15 | Monthly Progress Report
- **Trigger:** recurring, 1st of each month, for contacts in F3–F8
- **Steps:** email `M-RPT-1` with round #, items disputed, deleted, updated, score movement (start → current), next action and date · internal: list of files with no activity in 45+ days → task to CSM

---

## GRADUATE & EXPAND

### CR-16 | Goal Review → Graduation
- **Trigger:** stage = **F11 Goal Review**
- **Steps:**
  1. Task Strategist: 15-min Goal Review call (graduate, extend 2 rounds, or switch to the goodwill/negotiation track)
  2. On tag `cr-graduate` → move **F12 Graduated** · stop recurring billing · send **Results Report** `M-GRAD-1` (before/after table, credit habits checklist, keep monitoring)
  3. Day 1 → review + video testimonial request `M-REV-2`
  4. Day 3 → referral invite `M-REF-1` (referral link + partner reward per your referral program)
  5. Day 7 → CR-17 expansion offer

### CR-17 | Expand (the Full Circle back end)
- **Trigger:** tag `cr-graduate` + 7 days, or stage **F13**
- **Branch by `client_goal`:**
  - **Mortgage** → CR-18 handoff to partner lender (Rize Mortgage)
  - **Business funding** → `M-EXP-BIZ`: Business Credit System (90-day) + DFY Business Launch → book Strategist
  - **General / wealth** → `M-EXP-FCFG`: Profit Protection Audit ($1,497) or the masterclass → Accelerator
  - **Everyone** → Architect's Circle ($197/mo) offer Day 14 + 6-month credit check-in task

### CR-18 | Partner Referral Updates (Rize Mortgage & others)
- **Trigger:** tag `partner-referral-mortgage` + (stage change F4 / F6 / F11 / F12)
- **Condition:** `partner_share_consent` = Yes (captured in the onboarding form; without consent, share nothing)
- **Steps:** email the partner `M-PRT-1` with milestone only (no report contents, no account details): "Round 2 complete", "Goal review", "Ready for pre-qual conversation" · on F12: introduce the client and partner by email `M-PRT-2` · log a note

### CR-19 | Cancellation & Offboarding
- **Trigger:** tag `cr-cancel-requested` OR stage **Cancelled**
- **Steps:**
  1. **If** in cancel window (F1) → full stop, no charges, confirmation `M-CAN-1` within 1 business day; refund anything collected
  2. Else → stop future billing, confirm `M-CAN-2`, send final status summary, explain that pending bureau investigations may still update
  3. Task Billing Admin: close subscription, archive DisputeFox client, file note
  4. Day 30 → win-back `M-WB-1` (only if they cancelled for price or timing)

---

## OPS & GROWTH

### CR-20 | Internal SLA Watchdog
- **Trigger:** daily 8:00 AM
- **Checks → task + Slack/SMS to owner:** F2 > 5 days · F3 > 3 days · F6 > 5 days without a round sent · F5 past due by 7+ days · any invoice created while stage in F1–F3 (**compliance alarm** to Breyon)

### CR-21 | Complaint / Escalation
- **Trigger:** form `Client Concern` submitted, or keywords in inbound SMS/email (`refund`, `lawyer`, `complaint`, `scam`, `BBB`, `attorney general`)
- **Steps:** tag `cr-escalation` · immediate notification to Breyon · auto-ack `M-ESC-1` (within 1 hr, human follow-up within 1 business day) · task with 24-hr due · log the resolution in the note (compliance file)

### CR-22 | Long-Term Nurture & Win-Back
- **Trigger:** moved to **Lost**, **No-Show** after 14 days, or cancelled for price/timing
- **Steps:** biweekly education email for 90 days (FCRA rights, utilization, inquiries, credit myths) · monthly SMS "Ready to start? Free analysis" · invite to the masterclass and the $7 Playbook · re-enter CR-02 on booking
