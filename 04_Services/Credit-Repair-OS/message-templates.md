# Credit Repair OS — Message Templates

IDs match `workflows.md`. Merge fields use GHL syntax. The first SMS in each sequence includes "Reply STOP to opt out." Sender: FullCircle Financial Group, Credit Division.
Voice: calm, clear, encouraging. **Never** promise deletions or score points.

---

## Lead & Appointment
**M-LEAD-1 (SMS, instant):** Hi {{contact.first_name}}, it's FullCircle Financial Group. Thanks for reaching out about your credit! Grab a time for your free credit analysis here: [BOOKING LINK]. Reply STOP to opt out.

**M-LEAD-1E (Email):** *Subject: Your free credit analysis*
Hi {{contact.first_name}}, in a 30-minute analysis we'll go through all three bureau reports together, show you what's inaccurate or unverifiable, and map out a plan for your goal (home, car, business funding or just peace of mind). [BOOK]

**M-LEAD-2 (SMS, Day 1):** Still want that free credit analysis, {{contact.first_name}}? Spots this week: [LINK]
**M-LEAD-3 (Email, Day 3):** *Subject: What can (and can't) be disputed.* Explain inaccurate vs. accurate items, your FCRA rights, and why "remove everything" companies are a red flag. [BOOK]
**M-LEAD-4 (SMS, Day 6):** Last check-in from me. If now's not the time, no problem. Whenever you're ready: [LINK]

**M-APPT-1 (SMS + Email, on booking):** You're set for {{appointment.start_time}}. ✅ One step before the call: pull your 3-bureau report here so we can review it together → [MONITORING LINK]. It takes about 5 minutes.
**M-APPT-2 (SMS, 24h before if no report):** Quick reminder: we'll need your 3-bureau report for tomorrow's analysis: [MONITORING LINK]
**M-APPT-3 / M-APPT-4:** 24h and 1h reminders with the join link.

**M-NS-1 (SMS):** We missed you today, {{contact.first_name}}! No worries. Rebook here: [LINK]
**M-NS-2 / M-NS-3:** Day 1 email with the value recap, Day 3 SMS last rebook.

## Follow-Up After Analysis
**M-FU-1 (Email):** *Subject: Your credit plan, {{contact.first_name}}*
Recap: your goal ({{contact.client_goal}}), what we found, the round-by-round plan, and how billing works (nothing is charged until work is performed; you have 3 business days to cancel after signing). [REVIEW & ENROLL]
**M-FU-2/3/4:** Day 2 SMS check-in · Day 5 case study (results vary) · Day 10 final.

## Agreement
**M-AGR-1 (SMS):** Your agreement and disclosures are ready to review and sign: [LINK]. Take your time. Questions? Just reply here.
**M-AGR-2 (Email, signed):** *Subject: Welcome + your cancellation rights*
Welcome aboard! Attached are your signed agreement and the Consumer Credit File Rights disclosure. You may cancel without charge until **{{contact.cancel_window_end}}** using the Notice of Cancellation form or by replying CANCEL. Onboarding starts the next business day after that.

## Onboarding
**M-ONB-1 (Email + SMS):** You're officially in! 🎉 Two minutes of setup: 1) Log into your client portal [LINK] 2) Complete your onboarding form 3) Upload your ID and a proof of address dated within 60 days 4) Confirm your credit monitoring is active.
**M-ONB-2 (SMS, reminder):** We're almost ready to start, {{contact.first_name}}! Still needed: {{missing_items}}. Upload here: [PORTAL]
**M-ONB-3 (SMS):** You're fully onboarded ✅ Your specialist is reviewing your reports now. Your audit summary is next.
**M-MON-1 (SMS + Email):** Your credit monitoring is inactive, and we need it to track your results. Reactivate here: [LINK]

## Audit & Rounds
**M-AUD-1 (Email):** *Subject: Your credit audit & plan*
Here's what we found and what we're challenging first: [AUDIT VIDEO]. Starting point: EQ {{contact.score_start_eq}} · EX {{contact.score_start_ex}} · TU {{contact.score_start_tu}}. Round 1 goes out within 2 business days.
**M-RND-1 (SMS + Email):** 📬 Round {{contact.round_number}} is in the mail! The bureaus generally have 30 days to investigate. Watch your mailbox for letters from Equifax, Experian or TransUnion and upload them to your portal when they arrive. Please don't contact the bureaus or creditors about these items directly; let us handle it.
**M-RND-2 (SMS, day 30):** Have any bureau letters arrived? Snap a photo and upload them here: [PORTAL]

## Results
**M-RES-1 (SMS + Email):** Results time! Please refresh your credit monitoring today and upload any bureau letters: [PORTAL]
**M-RES-2 (SMS):** We're waiting on your updated report to log your results. It takes 2 minutes: [LINK]
**M-WIN-1 (SMS + Email):** 🏆 Good news, {{contact.first_name}}! This round: **{{contact.items_deleted_this_round}} item(s) removed or corrected.** Total so far: {{contact.items_deleted_total}}. Next round is being prepared now.
**M-RES-3 (Email):** This round the bureaus reported the items as verified. That's common in early rounds. Next we escalate: method-of-verification requests and disputes sent directly to the companies reporting the information. Here's the plan for Round {{next_round}}.

## Reviews & Referrals
**M-REV-1 (SMS, after first win):** Would you share a quick review of your experience so far? It really helps: [REVIEW LINK]
**M-REV-2 (Email, graduation):** Ask for a 60-second video testimonial plus a written review (consent to use; results-vary disclaimer added).
**M-REF-1 (Email):** Know someone who needs this? Share your link [REF LINK]. They get a free analysis, and you get [REFERRAL REWARD].

## Billing
**M-BIL-1 (Email, receipt):** Payment received for services performed in Round {{contact.round_number}} (mailed {{contact.round_sent_date}}). Thank you!
**M-BIL-2 (SMS):** Heads up: your payment for Round {{contact.round_number}} didn't go through. Update your card here: [LINK]
**M-BIL-3 (Email):** Payment issue, same link. Note that the file pauses after 7 days.

## Holds
**M-HOLD-1/2/3:** "We need you" → "Still here to help" → "We've paused your file. Reply START to resume."

## Monthly Report
**M-RPT-1 (Email, 1st of month):** *Subject: Your credit progress, {{month}}*
Round {{round_number}} · Items challenged {{items_disputed_total}} · Removed/corrected {{items_deleted_total}} · Scores: start → now (EQ/EX/TU) · Next step: {{next_action}} on {{next_action_date}}. Keep utilization low and avoid new applications for now.

## Graduation & Expansion
**M-GRAD-1 (Email):** *Subject: You did it. Your Credit Results Report 🎓*
Before/after table, credit habits checklist (utilization, autopay, no unnecessary inquiries, keep monitoring), and next-step options.
**M-EXP-BIZ:** Your personal credit is ready to support your business. Here's the 90-day Business Credit System + DFY Business Launch. [BOOK STRATEGIST]
**M-EXP-FCFG:** Credit was step one. Next: protect and structure what you earn. Free masterclass [LINK] or Profit Protection Audit [LINK].

## Partners (consent required)
**M-PRT-1 (to partner):** Update on {{contact.first_name}} {{contact.last_name_initial}}: milestone **{{milestone}}** reached. (No report details shared.)
**M-PRT-2 (intro email to client + partner):** "{{contact.first_name}}, meet AJ at Rize Mortgage. AJ, {{contact.first_name}} has completed our program and is ready for a pre-qualification conversation."

## Cancellation & Escalation
**M-CAN-1:** Your cancellation within the cancellation period is confirmed. No charges apply, and any payment collected will be refunded within [X] business days.
**M-CAN-2:** Cancellation confirmed. No further charges. Here's your final status summary. Bureau investigations already in progress may still update your reports.
**M-WB-1 (Day 30):** Checking in. If timing or budget has changed, we'd love to pick up where we left off.
**M-ESC-1 (auto, ≤1 hr):** Thank you for letting us know. Breyon has your message personally and will reach out within one business day.
