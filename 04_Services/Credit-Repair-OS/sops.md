# Credit Repair OS — Standard Operating Procedures

Each SOP lists **who**, **when**, **steps** and **done means**. Workflows referenced are in `workflows.md`.

---

## SOP-1 · Free Credit Analysis Call (Credit Strategist, 30 min)

**Before the call (2 hrs prior, task from CR-02):** open the client's monitoring report. Note negatives by type (collections, charge-offs, lates, inquiries, public records), utilization, and anything that looks mismatched (duplicate accounts, wrong balances or dates, unknown addresses).

| Min | Move |
|---|---|
| 0–5 | Goal and timeline: "What are you trying to qualify for, and by when?" → `client_goal`, `goal_target_date` |
| 5–15 | Walk the report together. Ask about each negative: "Is this yours? Is everything on it accurate?" Accurate items get no dispute; they're coached (utilization, goodwill, payoff strategy). |
| 15–22 | The plan: personal info cleanup → inquiries → inaccurate items → escalation. Explain rounds (~40 days each) and that results vary. |
| 22–27 | Bigger picture: utilization plan, credit-building tradelines, and where this leads (mortgage, business credit, the 4 pillars). |
| 27–30 | Next step: "I'll send the agreement and disclosures. Review them on your own time; you'll have 3 business days to cancel after signing. Nothing is charged until work is actually performed." Apply tag `cr-send-agreement`. |

**Never:** take payment on the call, promise outcomes, or suggest disputing accurate items.
**Done means:** notes logged, goal fields set, tag applied or the stage moved to Deciding.

## SOP-2 · Enrollment QA (CSM, same day as signature)

1. Open the signed packet. Confirm the disclosure was signed **before** the agreement (timestamps).
2. Verify agreement fields: price, billing plan, services, estimated timeline, client address.
3. Confirm `client_state_cleared` = Yes.
4. Confirm the card is on file and **no charge exists**.
5. Note: "Enrollment QA passed [initials/date]".

## SOP-3 · Onboarding (CSM, target ≤ 5 days)

1. 15-min welcome call (task from CR-06): set expectations (mail cadence, upload letters, keep monitoring active, don't apply for new credit without asking us, keep utilization under 30%, ideally under 10%).
2. Verify uploads: ID current and legible, proof of address ≤ 60 days and matching the address on the letters, monitoring active and importable into DisputeFox.
3. Check `doc_id_received`, `doc_poa_received`, `monitoring_active`.
4. If ChexSystems or EWS issues are reported → tag `track-chex`.
5. Create the client in DisputeFox (name, addresses, DOB, last 4 SSN as required by your setup) and link the monitoring account.

**Done means:** `cr-docs-complete` applied → the system moves the card to F3.

## SOP-4 · Audit & Round Building in DisputeFox (Dispute Specialist)

**Audit (≤ 2 days):**
1. Import the 3-bureau report. Run DisputeFox's audit/analysis view.
2. Build the **item list** in this priority order:
   1. Personal info: misspelled names, old or unknown addresses, employers
   2. Unauthorized hard inquiries (client confirmed they didn't apply)
   3. Inaccurate or incomplete negatives: wrong dates, balances or statuses, duplicates, re-aged accounts, accounts not the client's
   4. Unverifiable items (old collections, sold debts with broken chains)
3. Cross-check each item against the client's onboarding reasons. **No reason, no dispute.**
4. Record start scores and the negative count in GHL. Apply `cr-audit-done`.
5. Optional (high-value): 3-min Loom audit walkthrough → paste into `audit_video_url`.

**Mailing a round (≤ 2 days from task):**
1. Generate letters in DisputeFox (R1: bureau disputes · R2: MOV + furnisher disputes · R3: CFPB complaints + escalations).
2. Attach ID and proof of address as required. QA names, addresses and account numbers (partial/masked as appropriate).
3. Mail (certified mail recommended for R2+) or send through DisputeFox's mail service. Save tracking numbers.
4. Log the round in DisputeFox. In GHL, apply **`cr-round-sent`**. CR-09 handles the client message, dates and billing trigger.

**Logging results (≤ 48 hrs of refresh or upload):**
1. Pull the refreshed report or bureau letters into DisputeFox and mark each item deleted / updated / verified / no response.
2. In GHL, update `items_deleted_this_round`, `items_deleted_total`, `items_updated_total` and current scores (EQ/EX/TU, plus `score_current_mid`).
3. Apply **`cr-results-logged`**. CR-11 handles wins, the next round, the goal check and partner updates.
4. **No response within 30 days** of a bureau receiving a dispute → note it for an R2 escalation.

## SOP-5 · ChexSystems / EWS Track (Dispute Specialist, parallel)

1. Client requests their ChexSystems consumer disclosure (and Early Warning Services if relevant). Upload it in the portal.
2. Dispute inaccurate items through DisputeFox's ChexSystems procedure. For accurate items, coach on paying the reporting bank and requesting an update.
3. Track it with the tag `track-chex` and a note per round. It follows the same 35-day check cadence.

## SOP-6 · Monthly Progress Report Review (CSM, 1st business day)

1. CR-15 sends automated reports. Check the internal list of files with no activity for 45+ days.
2. For each stalled file: find the cause (monitoring lapsed, no uploads, specialist backlog, billing hold) → fix it or move the card.

## SOP-7 · Goal Review & Graduation (Strategist, 15 min)

1. Compare start vs. current: deletions, updates, scores, utilization.
2. Decide: **Graduate**, **Extend** (max 2 more rounds, with written client approval), or **Coach-only** (accurate items remain).
3. Graduate → tag `cr-graduate`. Results Report (CR-16) goes out. Pitch the next step based on goal (CR-17): mortgage handoff, Business Credit System, PPA or masterclass.

## SOP-8 · Cancellations & Refunds (Billing & Compliance Admin, ≤ 1 business day)

1. Acknowledge every cancellation in writing within 1 business day (CR-19).
2. In the cancel window: cancel everything, no charges, refund anything collected.
3. After it: stop future billing. Rounds already performed stay billable per the agreement. Refunds outside the policy need Strategist approval.
4. Archive in DisputeFox. Remove portal access. File note.

## SOP-9 · Complaint Handling (Breyon, 24 hrs)

1. CR-21 alerts. Call the client personally within 1 business day.
2. Listen, check the file, offer a resolution (re-explain, extra round, refund).
3. Log the complaint, root cause and resolution. Feed root causes into Friday's "one fix".

## SOP-10 · Weekly Ops Rhythm

| When | Who | What |
|---|---|---|
| Daily 8:00 | CSM | Review CR-20 SLA alerts. Clear onboarding blockers. |
| Daily | Specialist | Mail every round due. Log every result uploaded. |
| Mon | Strategist | Pipeline: analyses booked, deciding list, partner referrals |
| Wed | Billing | Failed payments, holds, compliance file spot check (5 files) |
| Fri | All | Scorecard (README) → red/green → one fix for next week |
| Monthly | Billing | Full compliance audit sample (10% of files) |

## Client Expectation Script (use everywhere)

> "Credit repair is a process, not a promise. We challenge information that's inaccurate, incomplete or can't be verified, about every 40 days, and we show you every result. Accurate information can't be disputed away, but we'll coach you on improving around it. Most of what happens is between the bureaus and your creditors, so results vary person to person."
