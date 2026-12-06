"""Builds the 7-page 2027 Annual Strategy Meeting Guide (PDF).
Run:  python3 build_guide.py  (writes ../Breyon-Ronica-2027-Annual-Strategy-Meeting-Guide.pdf)
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, NextPageTemplate, KeepTogether)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "Breyon-Ronica-2027-Annual-Strategy-Meeting-Guide.pdf")
NAVY, GOLD, CREAM, GREY = HexColor("#0A1F44"), HexColor("#C9A646"), HexColor("#F5EFE0"), HexColor("#6B6B6B")
FD = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("Serif", FD + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B", FD + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-I", FD + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Serif-BI", FD + "LiberationSerif-BoldItalic.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Serif", normal="Serif", bold="Serif-B", italic="Serif-I", boldItalic="Serif-BI")

W, H = letter
M = 0.75 * inch

st = {
    "eyebrow": ParagraphStyle("eyebrow", fontName="Serif-B", fontSize=9, textColor=GOLD, leading=12, spaceAfter=2),
    "h1": ParagraphStyle("h1", fontName="Serif-B", fontSize=30, textColor=NAVY, leading=35, spaceAfter=6),
    "lead": ParagraphStyle("lead", fontName="Serif-I", fontSize=14.5, textColor=NAVY, leading=20, spaceAfter=12),
    "h2": ParagraphStyle("h2", fontName="Serif-B", fontSize=14, textColor=NAVY, leading=18, spaceBefore=12, spaceAfter=6),
    "body": ParagraphStyle("body", fontName="Serif", fontSize=12, textColor=HexColor("#222222"), leading=16, spaceAfter=5),
    "li": ParagraphStyle("li", fontName="Serif", fontSize=12.5, textColor=HexColor("#222222"), leading=16.5,
                         leftIndent=18, bulletIndent=2, spaceAfter=5),
    "box": ParagraphStyle("box", fontName="Serif", fontSize=11.5, textColor=NAVY, leading=15.5, leftIndent=10, spaceAfter=3),
    "boxh": ParagraphStyle("boxh", fontName="Serif-B", fontSize=10.5, textColor=GOLD, leading=13, spaceAfter=5),
    "cell": ParagraphStyle("cell", fontName="Serif", fontSize=11, leading=14),
    "cellh": ParagraphStyle("cellh", fontName="Serif-B", fontSize=10, leading=13, textColor=white),
}

def rings(c, x, y, rmax, color, n=4, width=0.8):
    c.setStrokeColor(color); c.setLineWidth(width)
    for i in range(n):
        c.circle(x, y, rmax - i * rmax / (n + 1), stroke=1, fill=0)

def cover(c, doc):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, 0, W, H, fill=1, stroke=0)
    rings(c, W * 0.78, H * 0.70, 2.6 * inch, HexColor("#2A3F66"), n=5)
    c.setStrokeColor(GOLD); c.setLineWidth(1.4); c.circle(W * 0.78, H * 0.70, 1.15 * inch, stroke=1, fill=0)
    c.setFillColor(GOLD); c.circle(W * 0.78 + 1.15 * inch * 0.71, H * 0.70 + 1.15 * inch * 0.71, 5, stroke=0, fill=1)
    c.setFillColor(GOLD); c.setFont("Serif-B", 11)
    c.drawString(M, H * 0.47, "B R E Y O N   &   R O N I C A")
    c.setFillColor(white); c.setFont("Serif-B", 40)
    c.drawString(M, H * 0.47 - 52, "The 2027")
    c.drawString(M, H * 0.47 - 98, "Annual Strategy")
    c.drawString(M, H * 0.47 - 144, "Meeting")
    c.setStrokeColor(GOLD); c.setLineWidth(2); c.line(M, H * 0.47 - 166, M + 1.4 * inch, H * 0.47 - 166)
    c.setFont("Serif-I", 15); c.setFillColor(CREAM)
    c.drawString(M, H * 0.47 - 192, "Our money, travel, family, faith, work —")
    c.drawString(M, H * 0.47 - 212, "and what we each want for ourselves. Planned on purpose.")
    c.setFont("Serif", 10.5); c.setFillColor(GOLD)
    c.drawString(M, 0.9 * inch, "A 5-step guide  ·  Use with the 2027 Annual Strategy Spreadsheet")
    c.restoreState()

def inner(c, doc):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, H - 0.42 * inch, W, 0.42 * inch, fill=1, stroke=0)
    c.setFillColor(GOLD); c.setFont("Serif-B", 8.5)
    c.drawString(M, H - 0.27 * inch, "THE 2027 ANNUAL STRATEGY MEETING  ·  BREYON & RONICA")
    c.drawRightString(W - M, H - 0.27 * inch, "PROTECTION · STRUCTURE · LEVERAGE · SCALE")
    rings(c, W - 0.2 * inch, 0.2 * inch, 1.3 * inch, HexColor("#E8DFC8"), n=3, width=0.6)
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.line(M, 0.6 * inch, W - M, 0.6 * inch)
    c.setFillColor(GREY); c.setFont("Serif", 8.5)
    c.drawString(M, 0.42 * inch, "Plan on purpose. Review quarterly. Finish strong.")
    c.drawRightString(W - M, 0.42 * inch, f"{doc.page} / 7")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=letter, title="The 2027 Annual Strategy Meeting Guide — Breyon & Ronica",
                      author="Breyon Miller", leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=M)
fr = Frame(M, 0.75 * inch, W - 2 * M, H - 0.75 * inch - 0.7 * inch, id="f", leftPadding=0, rightPadding=0)
doc.addPageTemplates([PageTemplate(id="cover", frames=[fr], onPage=cover),
                      PageTemplate(id="inner", frames=[fr], onPage=inner)])
CW = W - 2 * M

def P(t, s="body"): return Paragraph(t, st[s])
def bullets(items, numbered=False):
    return [Paragraph(t, st["li"], bulletText=(f"{i+1}." if numbered else "•")) for i, t in enumerate(items)]

def box(title, items, bg=CREAM, title_color=GOLD):
    inner_ = [P(title, "boxh")] + [Paragraph(t, st["box"], bulletText="›") for t in items]
    t = Table([[inner_]], colWidths=[CW])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
                           ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t

def two_boxes(left, right):
    bw = ParagraphStyle("bw", parent=st["box"], textColor=white)
    def col(title, items, sty):
        return [P(title, "boxh")] + [Paragraph(t, sty, bulletText="›") for t in items]
    t = Table([[col(*left, st["box"]), col(*right, bw)]], colWidths=[CW / 2 - 4, CW / 2 - 4], spaceBefore=6)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, 0), CREAM), ("BACKGROUND", (1, 0), (1, 0), NAVY),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 11),
                           ("TOPPADDING", (0, 0), (-1, -1), 9), ("BOTTOMPADDING", (0, 0), (-1, -1), 9)]))
    return t

def step(n, name, minutes, lead, do, talk, sheet, walkout, talk_title="Talk about it"):
    s = [P(f"STEP {n} OF 5  ·  ABOUT {minutes} MINUTES", "eyebrow"), P(name, "h1"), P(lead, "lead"),
         P("Do this", "h2")] + bullets(do, numbered=True) + [P(talk_title, "h2")] + bullets(talk)
    s += [Spacer(1, 14), two_boxes(("IN THE SPREADSHEET", sheet), ("WALK OUT WITH", walkout))]
    return s

story = [NextPageTemplate("inner"), PageBreak()]

# ---- Page 2: Before the meeting
story += [P("BEFORE THE MEETING", "eyebrow"), P("Why we do this — and how to set it up", "h1"),
          P("Most couples plan a vacation more carefully than they plan a year. Once a year we sit down, away from the noise, "
            "and decide on purpose what our money, our calendar, our family and our faith will look like — "
            "and what each of us wants just for ourselves. Then we check in every quarter so the plan stays alive.", "lead"),
          P("Set the stage", "h2")]
story += bullets(["<b>Block 3–4 hours</b> on the calendar, phones on Do Not Disturb. A quiet room, a hotel lobby or a weekend away all work.",
                  "<b>Bring:</b> a laptop with the spreadsheet, this guide, both work calendars, last year's bank and card statements, "
                  "account balances (checking, savings, retirement, IUL cash value, debts) and your pay stubs or business P&amp;L.",
                  "<b>Prep separately</b> the week before: each of you answers Step 1 and Step 2 on the Meeting Worksheet tab on your own.",
                  "<b>Start with prayer</b> or a moment of gratitude, and plan something to celebrate when you finish."])
story += [P("Ground rules", "h2")]
story += bullets(["Dream before you budget. Money serves the vision — not the other way around.",
                  "Both voices are equal. Listen to understand, not to answer.",
                  "No “you always / you never.” We're on the same team, solving the same puzzle.",
                  "End with agreement written down — not just a good conversation."])
agenda = [["Step", "Focus", "Time", "Spreadsheet tabs"],
          ["1  Look Back", "Celebrate 2026, learn from it, rate every area of life", "30 min", "Meeting Worksheet · Life Wheel"],
          ["2  Dream & Decide", "Vision, theme and measurable goals in every area", "45 min", "Meeting Worksheet · Goals"],
          ["3  Money Plan", "Income, giving, saving, spending, sinking funds", "60 min", "Money Plan · Funds · College · Wedding"],
          ["4  Calendar the Year", "Trips, weddings, school, birthdays, church, rest", "30 min", "Travel · Key Dates · Calendar"],
          ["5  Commit", "Top 3 priorities, check-in dates, how we support each other", "20 min", "Quarterly Check-Ins · Dashboard"]]
t = Table([[Paragraph(c, st["cellh" if i == 0 else "cell"]) for c in row] for i, row in enumerate(agenda)],
          colWidths=[1.35 * inch, 2.75 * inch, 0.65 * inch, CW - 4.75 * inch], spaceBefore=8)
t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, CREAM]),
                       ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#D9CFB5")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                       ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
story += [P("The agenda", "h2"), t, PageBreak()]

# ---- Steps
story += step(1, "Look Back at 2026", 30,
              "You can't plan where you're going until you're honest about where you've been. Start with gratitude, then get the facts.",
              ["Share your three biggest wins of 2026 — each of you, out loud. Celebrate them.",
               "Name what didn't go as planned. Ask “what did it teach us?” instead of “whose fault was it?”",
               "Pull the money facts: total income, total giving, total saved, debt paid off, and today's net worth.",
               "Rate every area of life 1–10 on the Life Wheel — separately first, then compare.",
               "Decide what to <b>stop</b>, <b>start</b> and <b>keep</b> doing in 2027."],
              ["Where did our money actually go this year — and does that match what we say matters?",
               "Which area of the Life Wheel do we most want to move up next year?",
               "What's a moment from 2026 we never want to forget?"],
              ["<b>Meeting Worksheet</b> — Step 1 questions, one column each.",
               "<b>Life Wheel</b> (bottom of the worksheet) — your 1–10 ratings and the average."],
              ["A short list of wins to celebrate.", "Two or three lessons you'll carry forward.",
               "Your lowest-rated areas — they're where the biggest 2027 goals usually come from."]) + [PageBreak()]

story += step(2, "Dream & Decide", 45,
              "Paint the picture of your best year first. Then turn it into goals you can actually measure.",
              ["Answer: “It's December 2027 and this was our best year ever. What happened?” Write freely.",
               "Choose a word or theme for the year that you'll both remember.",
               "Each of you names three <b>personal</b> goals — career, health, learning, something just for you.",
               "Together, agree on three <b>shared</b> goals: financial, spiritual, family, marriage, travel.",
               "Make every goal measurable on the Goals tab: a start number, a target, an owner and a target quarter."],
              ["Spiritually, where do we want to grow — as individuals and as a couple?",
               "What does each of us need from the other to hit our personal goals?",
               "What are we saying <i>no</i> to this year so we can say yes to these?"],
              ["<b>Goals</b> — 28 starter goals across 10 areas. Rewrite them, delete what doesn't fit, add your own.",
               "Some goals pull live numbers (funds, trips, tithing, check-ins), so progress moves on its own."],
              ["A one-sentence vision and a theme word.", "3 personal goals each + 3 shared goals.",
               "Every goal with a number, an owner and a deadline."]) + [PageBreak()]

story += step(3, "Build the Money Plan", 60,
              "A budget is just telling your money where to go instead of wondering where it went. Every dollar gets a job.",
              ["Enter your monthly take-home income — every source — on the Money Plan.",
               "Give first: confirm the tithe % on Settings and any offerings or charity.",
               "Pay your future: retirement, IUL, investing, and the tax set-aside for business income.",
               "Size the big-ticket items on Travel, Wedding and College. Their totals become targets on Funds.",
               "Set monthly deposits for each sinking fund, then fill in living expenses until <b>Left to Assign = $0</b>."],
              ["What savings rate are we committing to? (The Dashboard shows it live.)",
               "Which debt goes first — and what do we do with that payment once it's gone?",
               "How much “no questions asked” money does each of us get every month?",
               "Are we on track for college and the wedding — or do we need to adjust the date, the amount or the plan?"],
              ["<b>Money Plan</b> — the budget calculator; the plan-at-a-glance does the math.",
               "<b>Funds</b> — compares what each goal needs per month with what you budgeted. Red gap = adjust.",
               "<b>College · Wedding · Travel</b> — the detail behind the big goals."],
              ["A balanced, zero-based monthly plan.", "Funded big goals with dates.",
               "A weekly 15-minute habit: log Transactions so the tracker stays current."]) + [PageBreak()]

story += step(4, "Calendar the Year", 30,
              "If it isn't on the calendar, it isn't real. Put the big rocks in first — before work fills every week.",
              ["Lock in your trips on the Travel tab: dates, who's going and a full cost estimate.",
               "Add family milestones: weddings, graduations, back-to-school, birthdays and your anniversary.",
               "Add spiritual dates: church events, retreats, conferences, serving days.",
               "Protect rest: weekly date night, days off and a no-work vacation week for each of you.",
               "Mark busy work seasons and tax deadlines so nothing sneaks up on you."],
              ["Which months look overloaded — and what can move?",
               "Where do we need to save extra because a big expense lands that month?",
               "What traditions do we want to start or keep this year?"],
              ["<b>Travel</b> — trip start dates and the wedding date flow onto Key Dates automatically.",
               "<b>Key Dates</b> — everything else, with category and estimated cost.",
               "<b>Calendar</b> — 2027 at a glance; days with events turn gold. Events and costs per month on the right."],
              ["Every trip and big event dated and priced.", "A balanced year — no month you'll dread.",
               "Date nights and rest already protected."]) + [PageBreak()]

story += step(5, "Commit & Keep the Rhythm", 20,
              "A plan only works if you come back to it. Agree on what matters most, then put the check-ins on the calendar.",
              ["Choose your top three priorities for 2027 — if nothing else gets done, these will.",
               "Confirm the four Quarterly Check-In dates (they're already on Key Dates — adjust them).",
               "Tell each other one specific way you'll support the other's goals this year.",
               "Decide how you'll celebrate when you hit a milestone — and put it in the budget.",
               "Pray over the plan, sign it below, and go celebrate."],
              ["<b>Weekly (15 min):</b> log transactions, glance at the Dashboard.",
               "<b>Monthly (30 min):</b> money date — update goal “Current” values and compare plan vs. actual.",
               "<b>Quarterly (60 min):</b> Quarterly Check-Ins tab — wins, what slipped, adjustments, next focus.",
               "<b>December:</b> the next Annual Strategy Meeting. Start again at Step 1."],
              ["<b>Quarterly Check-Ins</b> — numbers fill in from the tracker; you bring the conversation.",
               "<b>Dashboard</b> — open it first at every check-in."],
              ["Three shared priorities.", "Four check-in dates.", "Both signatures on the plan."],
              talk_title="The rhythm that keeps the plan alive")
sig = Table([["", "", ""], ["Breyon", "", "Ronica"]], colWidths=[CW * 0.44, CW * 0.12, CW * 0.44], spaceBefore=14)
sig.setStyle(TableStyle([("LINEABOVE", (0, 1), (0, 1), 0.8, NAVY), ("LINEABOVE", (2, 1), (2, 1), 0.8, NAVY),
                         ("FONTNAME", (0, 1), (-1, 1), "Serif-I"), ("TEXTCOLOR", (0, 1), (-1, 1), NAVY),
                         ("TOPPADDING", (0, 0), (-1, 0), 14)]))
story += [sig]

doc.build(story)
print("saved", OUT)
