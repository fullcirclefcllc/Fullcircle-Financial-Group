# Meta Campaign Launch Sheet: Free Credit Analysis
**Goal:** booked, qualified Free Credit Analysis calls · **Start budget:** $60/day ($50 prospecting + $10 retargeting) · **Owner:** Breyon
Strategy and math: `07_Operations/ads-to-appointments-playbook.md`. Funnel build: `../ghl-builder-brief.md` (D11–D14).

> **Don't launch until builder milestone M5 passes.** T17 (UTMs land on the contact) and T18 (Lead + Schedule deduplicated in Events Manager) must be green, or Meta optimizes blind.

---

## 1. Pre-Flight (check every box)

- [ ] Business Manager → ad account → payment method on file
- [ ] FB Page + Instagram account connected to the ad account
- [ ] Domain verified (Brand Safety → Domains)
- [ ] Dataset/pixel connected in GHL with Conversions API · test events seen as **Browser + Server**
- [ ] Aggregated events ranked: 1 `Purchase` · 2 `Schedule` · 3 `CompleteRegistration` · 4 `Lead`
- [ ] Landing page live on your domain, loads < 3 sec on phone, both disqualify paths tested
- [ ] Calendar has at least 15 open slots in the next 7 days (ads with no open slots waste money)
- [ ] CR-01 and CR-02 workflows **Published** (speed-to-lead SMS within 60 sec)
- [ ] All ad copy below run through the FCFG compliance gate

---

## 2. Naming Convention

`CR` = credit repair · then type · then detail. Names feed `utm_campaign` / `utm_content`, so **type them exactly**.

| Level | Name |
|---|---|
| Campaign | `CR_Leads_FreeAnalysis_2026Q4` |
| Ad set 1 (prospecting) | `CR_AS1_Broad_US_Lead` → rename to `..._Schedule` when you switch the optimization event |
| Ad set 2 (retargeting) | `CR_AS2_RT_30d` |
| Ads | `CR_AdA_MortgageReady` · `CR_AdB_HonestTruth` · `CR_AdC_CreditFirst` · `CR_AdR1_StillThinking` |

New creative later: next letter (`CR_AdD_...`). Never reuse a name for a different ad.

---

## 3. Settings to Type In

### Campaign: `CR_Leads_FreeAnalysis_2026Q4`
| Field | Set to |
|---|---|
| Buying type | Auction |
| Objective | **Leads** |
| Special Ad Categories | **Financial products and services (Credit)** · country: United States |
| Campaign budget (Advantage+) | **Off**: budgets set per ad set so retargeting can't be starved |
| A/B test | Off |

### Ad set 1: `CR_AS1_Broad_US_Lead`
| Field | Set to |
|---|---|
| Conversion location | Website |
| Dataset | your GHL-connected pixel |
| Performance goal | Maximize number of conversions |
| Conversion event | **`Lead`** (switch to `Schedule` once you hit ~50 bookings/week, see §7) |
| Daily budget | **$50** |
| Schedule | Start tomorrow 12:00 AM, no end date |
| Location | United States (remove any state where you are not cleared to offer credit services) |
| Age / gender | Locked by the Credit category: leave as is |
| Detailed targeting | **None (broad)**. The creative does the targeting |
| Placements | Advantage+ placements |
| Attribution | 7-day click, 1-day view |

### Ad set 2: `CR_AS2_RT_30d`
| Field | Set to |
|---|---|
| Conversion event | `Schedule` |
| Daily budget | **$10** (raise to $15 once the audience is over 1,000 people) |
| Custom audience: include | Website visitors, URL contains `credit-analysis`, last 30 days · IG/FB video viewers 50%+, last 30 days |
| Custom audience: exclude | Website visitors, URL contains `thank-you`, last 30 days · customer list (export of `cr-client` tag from GHL) |
| Everything else | Same as ad set 1 |

If Meta greys out a custom audience option under the Credit category, run ad set 2 as broad with only the retargeting ad. Its copy still works cold.

---

## 4. Tracking: paste into every ad

**Website URL:** `https://YOURDOMAIN.com/credit-analysis`
**URL parameters** (Ad → Tracking → Build a URL parameter):
```
utm_source=meta&utm_medium=paid&utm_campaign={{campaign.name}}&utm_content={{ad.name}}
```
Meta adds `fbclid` itself. The GHL page stores all five on the contact (builder D12), so every booked call traces back to its exact ad.

---

## 5. The Ads

Creatives are in `creatives/`. Meta auto-fits square images into Stories/Reels. Add 9:16 versions when you refresh in week 3.

| Ad name | Ad set | Image | Primary text | Headline | CTA |
|---|---|---|---|---|---|
| `CR_AdA_MortgageReady` | AS1 | `credit-01-mortgage-ready-1080x1080.png` | Playbook Ad A | Free 3-Bureau Credit Analysis | Book Now |
| `CR_AdB_HonestTruth` | AS1 | `credit-02-honest-truth-1080x1080.png` | Playbook Ad B | What Can Actually Be Fixed? | Learn More |
| `CR_AdC_CreditFirst` | AS1 | `credit-03-credit-first-capital-next-1080x1080.png` | Playbook Ad C | Credit First. Capital Next. | Book Now |
| `CR_AdR1_StillThinking` | AS2 | `credit-02-honest-truth-1080x1080.png` | below | Your Free Analysis Spot Is Open | Book Now |

**Ad R1 primary text:**
> Still thinking about it? Your free 30-minute Credit Analysis is still open.
> We'll go through all three bureau reports with you, show you what can be challenged and what can't, and give you a plan toward your goal, whether you decide to work with us or not.
> 👉 Pick a time that works for you. Results vary by individual.

**Description line (all ads):** Free · 30 minutes · No obligation. Results vary.

Turn **off** Advantage+ creative enhancements that rewrite text or add music. Generated text can break compliance.

---

## 6. Targets & Rules

| Metric | Target | Kill / fix at |
|---|---|---|
| Cost per lead (survey) | $15–$35 | > $50 after $150 spent on that ad |
| Lead → booked | 40–50% | < 30%: fix the page/calendar, not the ad |
| **Cost per booked call** | **≤ $60** | **> $120 (2× target) after $250 spent → turn the ad off** |
| Show rate | 65–75% | < 55%: check CR-02 reminders + thank-you video |
| Cost per enrolled client | ≤ $250 | > $400 for 2 weeks: review call script / offer |

**Rules:**
1. **Days 1–3: touch nothing.** Learning phase. Edits reset it.
2. **Monday kill:** turn off any ad over $120 per booked call with $250+ spent. Keep at least 2 live.
3. **Scale:** cost per booked ≤ $60 for 7 straight days → +20% budget every 3 days. Never more than +20% at once.
4. **Spike:** swap in a new creative before touching targeting or budget.
5. **Refresh:** new creative every 2–3 weeks, or when frequency on AS1 passes 3.0.
6. **Comments:** check daily. Hide anything posting personal credit details. Answer with "DM us, happy to help" only, never advice in public.

---

## 7. Switch the Optimization Event

When ad set 1 records **~50 `Schedule` events in 7 days**:
1. Duplicate `CR_AS1_Broad_US_Lead` → name it `CR_AS1_Broad_US_Schedule`, conversion event `Schedule`, same budget.
2. Run both 5 days. Keep whichever has the lower cost per booked call (from GHL, not Meta).
3. Same later for `Purchase` at ~50 enrollments per week.

---

## 8. Weekly Log (Friday, 15 minutes)

Pull spend from Ads Manager. Pull leads/booked/showed/enrolled from the GHL dashboard filtered by `utm_content` (builder D14).

| Week | Ad | Spend | Leads | Booked | Showed | Enrolled | $/booked | $/client | Action |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AdA | | | | | | | | |
| 1 | AdB | | | | | | | | |
| 1 | AdC | | | | | | | | |
| 1 | AdR1 | | | | | | | | |

Feed the totals into the Friday scorecard (`fcfg-weekly-scorecard`).
