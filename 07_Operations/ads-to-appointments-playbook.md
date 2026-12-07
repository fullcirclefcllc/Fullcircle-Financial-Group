# Ads → Appointments Playbook
### How to set up FCFG to run paid ads and fill the calendar with booked, qualified calls

**Short answer:** Use **GoHighLevel** as the CRM (it's already the platform the Credit Repair OS, webinar funnel and Academy are built for). Run **Meta (Facebook + Instagram) ads** to a **landing page with a short qualifying survey, then a calendar**. GHL handles speed-to-lead, reminders, tracking and follow-up. Your job is to show up to booked calls.

---

## 1. The CRM: What You Need

### GoHighLevel: which plan
> Prices change; confirm on GHL's pricing page.

| Plan | Approx. | Get it when |
|---|---|---|
| **Agency Starter** | ~$97/mo | Not enough. Limited sub-accounts, no API. Skip. |
| **Agency Unlimited** | ~$297/mo | **Start here.** Unlimited sub-accounts (FCOS Master + live FCFG + partner copies), API access for DisputeFox/Zapier, snapshots. |
| **Agency Pro (SaaS)** | ~$497/mo | Upgrade **when you start selling** Agency OS / Credit Repair OS to other businesses (SaaS mode lets you rebill them monthly). |

**Usage costs (pay as you go inside GHL):** phone number + SMS/calls (LC Phone), email sending (LC Email), A2P 10DLC registration fees, and optional AI add-ons (Conversation AI / Voice AI). Budget about **$50–$150/mo** at early volume.

### What GHL does in this setup (one platform, no stitching)
| Need | GHL feature |
|---|---|
| Landing page + survey | Sites → Funnels + Surveys |
| Booking | Calendars (round-robin if you add a setter) |
| Speed to lead | Workflows (CR-01) + mobile app push + optional AI booking bot |
| Reminders / no-show recovery | Workflows CR-02, CR-03 |
| Pipeline | Opportunities (CR Sales pipeline) |
| Ad tracking | Meta Conversions API integration + attribution reports |
| Contracts, payments, portal | Documents & Contracts, Payments (Stripe), Client Portal |
| Training | Memberships (Academy) |

### The rest of the stack
| Tool | Purpose | Cost |
|---|---|---|
| **Meta Business Manager + ad account** | Run ads, verify your domain, connect the pixel | Free + ad spend |
| **Domain** (e.g. `fullcirclefg.com`) + subdomain for funnels | Landing pages + email deliverability | ~$15/yr |
| **Zoom or Google Meet** | Analysis calls (link auto-added by GHL calendar) | Free–$15/mo |
| **Stripe** | Payments through GHL | 2.9% + 30¢ |
| **DisputeFox** | Credit repair fulfillment | Existing |
| **Credit monitoring affiliate** | Report pulled before the call | Free (affiliate) |

---

## 2. The Funnel (ad → booked call)

```
META AD (Special Ad Category: Credit)
   │
   ▼
LANDING PAGE  →  4-question survey  →  qualified? ── no ──► $7 Playbook / nurture (CR-22)
   (credit-analysis.html)                 │
                                         yes
                                          ▼
                                  CALENDAR (Free Credit Analysis, 30 min)
                                          │
                                          ▼
               THANK-YOU: "Pull your 3-bureau report before the call" + 60-sec video
                                          │
                     CR-02 reminders (24h, 1h) + Strategist prep task
                                          │
                       SHOWED ──► analysis call ──► online enrollment (CR-05)
                       NO-SHOW ─► CR-03 rebook
```

**Why landing page + survey instead of Meta instant forms:** instant forms get cheaper leads but far more junk and fewer bookings. Survey-then-calendar leads cost more but book themselves and show up. **Start with the landing page.** Test instant forms later as a second ad set, with a setter or AI calling within 5 minutes.

**Qualifying survey (4 questions, on the page):**
1. What's your main goal? *Buy a home · Buy a car · Business funding · Lower rates · Peace of mind*
2. When do you want to reach it? *0–3 months · 3–6 · 6–12 · Just exploring*
3. Are you currently in an active bankruptcy? *Yes / No*. Yes → attorney referral message, no calendar.
4. Are you employed or self-employed with steady income? *Yes / No*. No → nurture + $7 Playbook.

---

## 3. Meta Setup (one time, about 2 hours)

1. **Business Manager:** create it, add the ad account and payment method, add the FB page + IG account.
2. **Verify your domain** (Brand Safety → Domains) using a DNS record.
3. **Pixel + Conversions API:** create a dataset/pixel. Connect it in GHL (Settings → Integrations → Facebook → Conversions API) so server-side events fire.
4. **Events to track:**
   | Event | Fires when | Use |
   |---|---|---|
   | `Lead` | Survey submitted | Early optimization |
   | `Schedule` | Appointment booked | **Optimize for this** once you have ~50/week |
   | `CompleteRegistration` | Showed to call (send from GHL workflow) | Quality signal |
   | `Purchase` | Enrolled / first paid round | True ROI |
5. **Campaign settings:**
   - Objective: **Leads** → conversion location: Website → event: `Lead` at first, switch to `Schedule` at volume
   - **Special Ad Category: Credit.** Required for credit services. Meta then limits age, gender and ZIP targeting, so plan for **broad targeting** with location set to the US (or your licensed/cleared states).
   - Placements: Advantage+ (automatic)
   - Budget: start **$50/day** (one campaign, one ad set, 3–4 creatives)
6. **Retargeting ad set** ($10–$15/day): landing page visitors who didn't book (30 days) + video viewers. Message: "Still thinking about it? Your free analysis spot is open."

---

## 4. Creatives & Copy

Files: `04_Services/Credit-Repair-OS/funnel/creatives/` (square). Rotate 3–4 at a time and refresh every 2–3 weeks.
**Exact campaign settings, names and UTMs:** `04_Services/Credit-Repair-OS/funnel/meta-launch-sheet.md`.

**Ad A: Mortgage-ready angle**
> Planning to buy a home in the next 6–12 months? Your credit report decides your rate before a lender ever meets you.
> In a free 30-minute Credit Analysis, we'll review all three bureau reports with you, flag what's inaccurate or unverifiable, and map a plan toward your goal.
> 👉 Book your free analysis. Spots are limited each week.
*Headline:* Free 3-Bureau Credit Analysis · *CTA:* Book Now

**Ad B: Myth-busting angle**
> "Credit repair" companies that promise to delete everything? Red flag.
> Here's the truth: inaccurate, incomplete and unverifiable information can be challenged under federal law. Accurate information can't, but you can build around it.
> Book a free analysis and see what actually applies to *your* reports.
*Headline:* What Can Actually Be Fixed? · *CTA:* Learn More

**Ad C: Business owner angle**
> Your business can't get funded on credit that isn't ready. Fix the foundation first, then build business credit on your entity's own profile.
> Free Credit Analysis → a clear plan for personal and business credit.
*Headline:* Credit First. Capital Next. · *CTA:* Book Now

**Rules:** no point promises, no "guaranteed deletions", no "you have bad credit" (personal attribute). Speak to goals. Results always marked "vary". Run new ads through the FCFG compliance gate.

---

## 5. Speed to Lead (where most money is lost)

| Lead type | Response | Who |
|---|---|---|
| Booked on calendar | Instant SMS + email confirmation, reminders | CR-02 (auto) |
| Survey done, didn't book | SMS in < 1 min with booking link, call within 5 min | CR-01 + you/setter |
| Instant form lead (if tested) | Call within 5 min, SMS instantly | Setter or GHL Voice/Conversation AI |

**Add a setter at ~20 leads/week:** a part-time appointment setter (commission or $15–$20/hr) working the GHL mobile app on CR-01 tasks. Before that, turn on GHL **Conversation AI** in booking mode for SMS/DM replies. Review its conversations daily for compliance.

---

## 6. Budget Math (credit analysis funnel)

| Step | Benchmark | At $1,500/mo ($50/day) |
|---|---|---|
| Cost per lead (survey) | $15–$35 | ~60 leads |
| Lead → booked | 40–50% | ~27 booked |
| Show rate (with reminders + report pull) | 65–75% | ~19 calls |
| Call → enrolled | 35–45% | **~7 new clients/month** |
| Cost per client | | **~$215** |

Each credit client also feeds the back end: business credit ($2,500–$5,000), PPA ($1,497), mortgage partner referrals, the Accelerator and the Circle. Track **revenue per client at 6 months**, not just the first fee.

**Scale rule:** when cost per *booked call* stays under target for 7 days, raise budget 20% every 3 days. When it spikes, swap creatives before touching targeting.

---

## 7. Daily / Weekly Rhythm

| When | Do |
|---|---|
| Daily, 10 min | GHL app: new leads called? Today's calls prepped (report reviewed)? |
| Mon | Ads Manager: kill creatives over 2× target cost per booked call |
| Wed | Listen to 2 call recordings → tighten the analysis script |
| Fri | Scorecard: spend · CPL · cost per booked · show % · close % · cost per client |

---

## 8. Setup Checklist (in order)

- [ ] GHL Agency Unlimited + FCOS Master sub-account
- [ ] Domain + funnel subdomain connected · email domain authenticated (SPF/DKIM/DMARC)
- [ ] Phone number + **A2P 10DLC submitted** (longest wait; do day 1)
- [ ] Stripe connected
- [ ] CR Sales pipeline + custom fields (`ghl-import-credit-repair.csv`)
- [ ] Calendar: Free Credit Analysis (30 min, buffers, Zoom link, max calls/day)
- [ ] Landing page + survey + calendar from `04_Services/Credit-Repair-OS/funnel/credit-analysis.html`
- [ ] Thank-you page with monitoring link + 60-sec video
- [ ] Workflows CR-01 → CR-04 live and tested
- [ ] Meta: Business Manager, domain verified, pixel + CAPI connected in GHL, events firing (test with Events Manager)
- [ ] Ads: Special Ad Category Credit, $50/day, 3–4 creatives, retargeting $10–$15/day
- [ ] Attorney sign-off on the agreement packet before the first enrollment
