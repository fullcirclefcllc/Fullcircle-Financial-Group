# Architect's Academy → CRM → Full Circle OS
## How to use the Academy, build it inside GoHighLevel, and duplicate it as your own operating system

**Bottom line:** Treat `training/index.html` as the **blueprint and prototype**, and GoHighLevel as the **production system**. Build the Academy once in a master GHL sub-account and wire it to your funnels, tags and pipelines. Then save the whole account as a **Snapshot**. That snapshot is your FCOS: one click loads it into any new sub-account (yours, a partner's, or an Agency OS buyer's).

---

## 1. The Best Ways to Use the Academy (in order of revenue impact)

| # | Use | Audience | How it makes money |
|---|---|---|---|
| 1 | **Delivery engine for the Architect's Accelerator** | Webinar buyers | The Academy *is* the curriculum. You teach live once a week while the videos do the repetition, which is what makes one-to-many possible. |
| 2 | **Pre-sale and nurture asset** | Webinar attendees, $7 buyers, leads | Module 1 is free as the attendee bonus. Prospects who watch the pillars arrive at calls pre-sold, so calls get shorter and close rates go up. |
| 3 | **Client onboarding** | Foundation / Blueprint / DWY clients | Assign the matching pillar lessons before each milestone. Fewer repeat explanations and better-prepared clients. |
| 4 | **Partner certification** | AJ / Rize and other referral partners | The "Referral Partner" track (FCFG Modules 1–4) lets partners explain the offer correctly and refer better-fit clients. Certified partners get co-branded assets. |
| 5 | **Team and VA onboarding** | Staff, closers, VAs, ops agents | FCOS track = how the firm runs. A new hire is useful in a week, not a month. |
| 6 | **A product you sell** | Agencies (Agency OS buyers) | The Academy plus its snapshot becomes the "training portal" line item in Agency OS Starter, Growth and Enterprise. |

**Access matrix (what each person sees):**

| Role | FCFG Track | FCOS Track | Accelerator Sessions | Circle |
|---|---|---|---|---|
| Free attendee | Module 1 | — | — | — |
| Accelerator buyer | All | — | ✓ | 90 days |
| Private client | Pillars they're installing | — | — | ✓ |
| Referral partner | Modules 1–4 | — | — | optional |
| Team / VA | All | All | — | — |
| Agency OS buyer | White-labeled copy of both | ✓ | — | — |

---

## 2. The Best Way to Create the Content

**Use what's already written.** Every lesson in `training/index.html` already has a scene-by-scene script (the **Video Transcript** tab), key takeaways and a quiz. Don't rewrite. Record from it.

**Recording setup (good enough to sell):**
- Camera: phone or webcam at eye level, window light in front of you
- Mic: a $50–$100 USB or lavalier mic. Audio matters more than video.
- Screen: open the lesson's animated walkthrough (or `webinar-deck.html`) fullscreen and record screen plus face with **Loom** or **Descript**
- Length: 5–10 minutes per lesson. One idea per video.
- Batch: record one module per session (3–5 videos in about 90 minutes). The whole Academy is roughly 6–8 recording sessions.

**Format per lesson (the same every time):**
1. Hook (15 sec): the problem this lesson solves
2. Teach (4–8 min): follow the scenes
3. Proof (30 sec): case study or example, with "results vary"
4. Action step (30 sec): what to do or fill in now
5. Quiz and resource download below the video

**Production order (fastest path to revenue):**
1. FCFG Modules 1–3 (orientation, 4 pillars, offer stack). Needed for the Accelerator and partners.
2. Accelerator weekly session recordings. These record themselves when you teach live.
3. FCFG Modules 4–6
4. FCOS track (internal; can stay as the animated walkthroughs longer)

**Shortcut while recording:** the HTML Academy already plays narrated walkthroughs. Put a recording's link in `VIDEO_OVERRIDES` (or drop MP3s in `training/audio/`) and the portal upgrades lesson by lesson.

---

## 3. Building It in GoHighLevel (the production system)

> GHL renames menus often. The names below are current as of writing; if one moved, search GHL's help center for the feature name.

### 3a. Courses (Memberships → Courses / Client Portal)

Create one **Product** per track, with **Categories = Modules** and **Lessons = Lessons**:

| Product | Categories (modules) |
|---|---|
| FCFG Academy — Master the Offer | Orientation · 4-Pillar Framework · Offer Stack · Who We Serve · Sales Conversation · Client Journey |
| FCOS Academy — Run the System | OS Overview · Pipeline & CRM · Virtual Ops Team · Fulfillment Systems · Agency OS |
| Architect's Accelerator | Week 1–6 (live replays + workbook downloads) |
| Free: Module 1 Preview | FCFG Orientation only |

For every lesson:
- **Video:** upload to GHL, or embed the Loom/YouTube (unlisted)
- **Description:** paste the Key Takeaways
- **Downloads:** attach the SOP or template from the Resources tab (export the `.md` files to PDF)
- **Quiz:** use GHL's lesson quiz/assessment feature and copy each question from the HTML Academy
- **Drip / lock:** lock each module behind the previous one (matches "Pass the knowledge check")
- **Certificate:** enable course-completion certificates if your plan includes them. Otherwise use the "Course Completed" workflow to email the certificate.

**Branding:** course theme navy #0A1F44 / gold #C9A646 / cream #F5EFE0. Upload the logo and use a custom domain like `academy.yourdomain.com`.

### 3b. Offers (access control)

Create **Offers** that bundle products, then grant them by workflow, never by hand:

| Offer | Includes | Granted when |
|---|---|---|
| Attendee Bonus | Free: Module 1 Preview | Tag `webinar-attended` |
| Accelerator | FCFG Academy + Accelerator | Order form paid |
| Client Access | FCFG Academy | Pipeline stage → Enrolled |
| Partner Certification | FCFG Academy (Modules 1–4) | Tag `partner-approved` |
| Team | FCFG + FCOS | Manual: new hire |

### 3c. Communities

The **Architect's Circle** ($197/mo) and Accelerator cohorts live in GHL Communities, with a channel per cohort. Access is gated by the same offers and by recurring payment status.

### 3d. Automation (the part that makes it an OS)

Build these workflows (full list in `05_Templates-and-Proposals/webinar-funnel/ghl-import-webinar.csv`):

1. **Payment → Access:** Order paid → grant offer → welcome email/SMS → pipeline stage → task for the Done-For-You Business Launch
2. **Progress → Nudge:** No login in 7 days → reminder SMS. Module completed → congrats email plus next step.
3. **Completion → Upsell:** Course completed → certificate → tag `certified` → upgrade offer (Circle, CFO retainer, or Blueprint/DWY credit)
4. **Pipeline sync:** Academy milestones update the client's Opportunity in the 12-stage pipeline. Milestone Review is triggered by completing the matching pillar module.
5. **Partner loop:** Partner certified → co-branded webinar link plus referral tracking link

### 3e. Funnels

Rebuild the three webinar pages in **Sites → Funnels** (copy the section copy from the HTML files, apply brand colors, embed the GHL form and order form). Funnel steps: Registration → Thank You → (Webinar event) → Offer/Order → Upsell (Circle at $197/mo, one-click) → Welcome.

---

## 4. Duplicating It: Making It *Your* OS

### The structure

```
GHL Agency Account (yours)
├── FCOS MASTER (sub-account)  ← build and perfect everything here. Never use it for live clients.
│     ├── Funnels: webinar, $7 book, PPA, Agency OS sales
│     ├── Memberships: FCFG + FCOS + Accelerator
│     ├── Pipelines: 12-stage client + Webinar + Agency OS
│     ├── Workflows, forms, calendars, custom fields, tags, email/SMS templates
│     └── Dashboard: weekly scorecard KPIs
│
├── Snapshot: "FCOS v1.0 — Financial Architect OS"   ← saved from MASTER
│
├── FCFG (live sub-account)          ← your real business, loaded from the snapshot
├── Partner: Rize Mortgage           ← co-branded version for partners
└── Agency OS buyers (one each)      ← loaded from "Agency OS" snapshot (white-labeled)
```

### Steps
1. **Build in MASTER only.** Placeholders everywhere ({{custom_values.business_name}}, {{custom_values.calendar_link}}, {{custom_values.brand_color}}) so a copy can be rebranded in minutes.
2. **Save a Snapshot** (Agency view → Account Snapshots → Create). Name it with a version: `FCOS v1.0 (2026-12)`.
3. **Load it** into the live FCFG sub-account and into any new sub-account. Update custom values, connect Stripe, the domain, phone number and email.
4. **Version control:** when you improve MASTER, save `v1.1` and push updates to sub-accounts. Keep a changelog (add one to this doc). Test-load each version into a sandbox sub-account before pushing it out.
5. **Check what transfers.** Snapshots carry funnels, workflows, pipelines, forms, custom fields/values, templates and (on current GHL) membership courses. Contacts, payment integrations, phone numbers and domains do **not** transfer. Verify course content after loading.

### Sell it (this becomes recurring revenue)
- **Agency OS:** load the Agency OS snapshot into the buyer's sub-account: Starter $2,997 / Growth $7,500 / Enterprise $15,000+ (see `web-setup/README.md`)
- **SaaS mode:** charge buyers a monthly fee for their sub-account ($97–$197/mo markup on top of your GHL plan)
- **Licensed Academy:** offer the FCFG Academy as a white-label training product inside their portal

---

## 5. Where the HTML Academy Still Fits

| Keep using `training/index.html` for | Why |
|---|---|
| The master curriculum and scripts | Single source of truth to copy into GHL and record from |
| A backup / standalone portal | Works without any platform. Host on your domain if GHL is ever down or changed. |
| Demos in sales calls | Show agencies "this is the training portal you get" |
| Rapid iteration | Change a lesson in minutes, then port it to GHL |

---

## 6. 21-Day Build Order

| Days | Build |
|---|---|
| 1–3 | MASTER sub-account: custom values, brand, domain, tags/fields from the CSV |
| 4–7 | Memberships: create products, categories and lessons. Paste takeaways and quizzes. Use the animated walkthrough recordings or Loom placeholders. |
| 8–10 | Offers + workflows: Payment → Access, Completion → Upsell, Progress nudges |
| 11–13 | Webinar funnel pages + order form + email/SMS sequences |
| 14 | **First live webinar** (record it; it becomes the replay and the evergreen version) |
| 15–18 | Record FCFG Modules 1–3 on camera and swap them in |
| 19 | Save `FCOS v1.0` snapshot and load it into the live FCFG account |
| 20–21 | Load a partner copy for Rize Mortgage and run a co-branded webinar invite |

**KPIs to watch inside the system:** registrations, show rate, Accelerator buyers, Academy activation rate (logged in within 48 hrs, target 80%+), module completion rate (60%+), certified → upgrade rate (10%+), Circle retention (month 3+).
