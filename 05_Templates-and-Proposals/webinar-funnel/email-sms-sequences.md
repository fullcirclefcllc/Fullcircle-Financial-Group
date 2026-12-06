# Webinar Email & SMS Sequences

Load these into GHL workflows (see `ghl-import-webinar.csv`). Merge fields use GHL syntax: `{{contact.first_name}}`. Replace `[LINK]` placeholders with your GHL trigger links so clicks are tracked and tagged.

Sender: Breyon Miller, FullCircle Financial Group. Every SMS ends with "Reply STOP to opt out" on the first message of each sequence.

---

## A. Registration → Live (Workflow: `WEB | Registered`)

### A1 — Email · Immediately · "You're in: Stop Earning. Start Owning."
Hi {{contact.first_name}},

Your seat is saved for **Stop Earning. Start Owning.**, the 4-Pillar Masterclass.

🗓 **[Day, Date] at [Time] ET**
🔗 **Join link:** [ZOOM LINK]
📅 Add it to your calendar: [CALENDAR LINK]

Here's what we'll cover:
1. The structure problem hiding inside most six-figure incomes
2. The order to protect, structure and leverage, and why order matters
3. How our clients build business credit and liquidity without starting over

**Show up live.** Live attendees get the Leakage Scorecard and free access to Module 1 of the Architect's Academy.

One quick thing: hit reply and tell me the #1 money question you want answered. I'll answer the top questions live.

See you there,
Breyon Miller
The Financial Architect

### A1-SMS · Immediately
{{contact.first_name}}, you're registered for Stop Earning. Start Owning. on [Day] at [Time] ET. Save this number. I'll text your link before we go live. – Breyon, FullCircle Financial Group. Reply STOP to opt out.

### A2 — Email · Day after registration · "The question I get every week"
Subject: "I already have an LLC…"

{{contact.first_name}},

The most common thing I hear from high earners is "I already have an LLC, so I'm structured."

Having an LLC is like having a front door. It doesn't mean you have a house.

Structure means protection layered in the right order, entities that do different jobs, and capital you can access without a bank deciding for you. On [Day] I'll show you the whole blueprint, including the before-and-after of a $385K realtor we worked with.

[ADD TO CALENDAR]

– Breyon

### A3 — Email · 24 hrs before · "Tomorrow: bring this number"
{{contact.first_name}}, we go live tomorrow at [Time] ET.

Before you join, find one number: **what you paid in taxes last year.** You'll use it during the masterclass to see your own leakage.

Join link: [ZOOM LINK]

### A4 — SMS · Morning of
Today at [Time] ET: Stop Earning. Start Owning. Grab a pen and last year's tax number. Link: [ZOOM LINK]

### A5 — Email · 1 hr before · "We start in 60 minutes"
Join here: [ZOOM LINK]. Stay to the end for the Leakage Scorecard + Academy access.

### A6 — SMS · 15 min before
We're live in 15 min, {{contact.first_name}}. Join: [ZOOM LINK]

### A7 — SMS · At start time
We're LIVE. Come in: [ZOOM LINK]

---

## B. Post-Webinar: Attended, Didn't Buy (Workflow: `WEB | Attended – No Purchase`)

### B1 — Email · 1 hr after · "Replay + your Leakage Scorecard"
{{contact.first_name}}, thank you for showing up tonight.

Here's what I promised:
- 📊 **Leakage Scorecard:** [LINK]
- 🎓 **Academy Module 1 (free):** [LINK]
- ▶️ **Replay** (up for 72 hrs): [LINK]

If tonight hit home, **The Architect's Accelerator** is open: 6 weeks, live with me, pillar by pillar. Attendee pricing and the Done-For-You Business Launch bonus end in 72 hours.

👉 [ACCELERATOR LINK]

Earning $300K+ or running a business doing $500K+? Apply for a private strategy call instead: [APPLICATION LINK]

– Breyon

### B2 — SMS · Next morning
{{contact.first_name}}, the replay + your Leakage Scorecard are here: [LINK]. Accelerator attendee pricing ends in 48 hrs.

### B3 — Email · Day 2 · "What the next 6 weeks look like"
Walk week by week (Audit → Protection → Structure → Credit → Tax & Liquidity → Blueprint). End with the Leakage Guarantee and the link.

### B4 — Email · Day 2 PM · FAQ email
"Is this tax advice? Do I have to buy insurance? What if I miss a session? I already have an LLC." Answer each in 2 lines (copy from offer.html FAQ). Link.

### B5 — Email · Day 3 AM · "Closing tonight"
Subject: Attendee pricing ends at midnight
Short and direct. Restate the stack, the price ($1,997 or 3 × $747) and the guarantee. Note that the DFY Business Launch bonus ($1,500) goes away at midnight. Link.

### B6 — SMS · Day 3, 6 PM
Last call, {{contact.first_name}}: Accelerator attendee pricing + DFY Business Launch bonus end at midnight. [LINK]

### B7 — SMS · Day 3, 10 PM
2 hours left. [LINK]

### B8 — Email · Day 4 · "Doors closed (one option left)"
Cart closed. Offer the next path: book a strategy call or join the Architect's Circle ($197/mo) and get notified of the next cohort.

---

## C. Registered, Didn't Attend (Workflow: `WEB | No-Show`)

### C1 — Email · 1 hr after · "You missed it, but here's the replay"
Replay link (72 hrs), the Scorecard and the Accelerator link. Lead with the one big idea: "You don't have a money problem. You have a structure problem."

### C2 — SMS · Next morning
Missed last night? Replay is up for 72 hrs: [LINK]

Then the same close sequence as B3–B8 (filter: `webinar_replay_watched`).

---

## D. Clicked Offer, Didn't Buy (Workflow: `WEB | Offer Click – No Purchase`)

### D1 — Task for Breyon/VA · Within 2 hrs
Call or text personally: "Saw you checking out the Accelerator. Any questions I can answer before the deadline?"

### D2 — SMS · auto, 3 hrs after click
{{contact.first_name}}, saw you looked at the Accelerator. Questions? Reply here and I'll answer personally. – Breyon

---

## E. Purchased (Workflow: `WEB | Accelerator Purchased`)

### E1 — Email · Immediately · "Welcome to the Accelerator"
- Login to the Academy (GHL membership invite is sent automatically)
- Session schedule + Zoom link for all 6 weeks
- Step 1: complete the intake form [LINK] so we can start your DFY Business Launch
- Join the Architect's Circle community [LINK]

### E2 — SMS · Immediately
Welcome to the Architect's Accelerator, {{contact.first_name}}! Check your email for your Academy login. First session: [Date/Time].

### E3 — Week 5 · Upgrade email · "Your blueprint is almost done. Who builds it?"
Offer the private install with tuition credited within 60 days. Link to the strategy call.
