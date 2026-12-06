"""Builds the Breyon & Ronica 2027 Annual Strategy Meeting workbook.
Run:  python3 build_workbook.py  (writes ../Breyon-Ronica-2027-Annual-Strategy-Spreadsheet.xlsx)
"""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.chart import BarChart, LineChart, DoughnutChart, Reference, Series
from openpyxl.chart.series import DataPoint
from openpyxl.chart.label import DataLabelList
from openpyxl.comments import Comment

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "Breyon-Ronica-2027-Annual-Strategy-Spreadsheet.xlsx")

NAVY, GOLD, CREAM = "0A1F44", "C9A646", "F5EFE0"
INFILL, BLUE, GREEN, GREY = "FFF8E1", "1F3FBF", "007A33", "8A8A8A"
HF, BF = "Georgia", "Arial"
CUR = '$#,##0;($#,##0);"-"'
CUR2 = '$#,##0.00;($#,##0.00);"-"'
PCT = '0%;(0%);"-"'
DATE = 'mmm d, yyyy'

def fill(c): return PatternFill("solid", start_color=c, end_color=c)
thin = Side(style="thin", color="D9CFB5")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

TABS = ["Start Here", "Dashboard", "Meeting Worksheet", "Goals", "Money Plan",
        "Monthly Tracker", "Transactions", "Funds", "College", "Wedding", "Travel",
        "Key Dates", "Calendar", "Quarterly Check-Ins", "Settings"]
wb = Workbook()
S = {}
for i, n in enumerate(TABS):
    S[n] = wb.active if i == 0 else wb.create_sheet(n)
    S[n].title = n
    S[n].sheet_view.showGridLines = False
    S[n].sheet_properties.tabColor = GOLD if n in ("Start Here", "Dashboard") else NAVY
    S[n].page_setup.orientation = "landscape"
    S[n].sheet_properties.pageSetUpPr.fitToPage = True
    S[n].page_setup.fitToWidth = 1
    S[n].page_setup.fitToHeight = 0

# ---------------------------------------------------------------- helpers
def title(ws, text, ncols, sub=None):
    for c in range(1, ncols + 1):
        ws.cell(1, c).fill = fill(NAVY)
        if sub:
            ws.cell(2, c).fill = fill(CREAM)
    ws.cell(1, 1, text).font = Font(name=HF, size=18, bold=True, color=GOLD)
    ws.cell(1, 1).alignment = Alignment(vertical="center", indent=1)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    ws.row_dimensions[1].height = 38
    if sub:
        ws.cell(2, 1, sub).font = Font(name=HF, size=11, italic=True, color=NAVY)
        ws.cell(2, 1).alignment = Alignment(vertical="center", indent=1)
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
        ws.row_dimensions[2].height = 22

def hdr(ws, row, col, labels, bg=NAVY, fg="FFFFFF", height=30):
    for i, lab in enumerate(labels):
        c = ws.cell(row, col + i, lab)
        c.font = Font(name=HF, size=10, bold=True, color=fg)
        c.fill = fill(bg)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = height

def section(ws, row, text, ncols, col=1):
    for c in range(col, col + ncols):
        ws.cell(row, c).fill = fill(CREAM)
        ws.cell(row, c).border = Border(bottom=Side(style="medium", color=GOLD))
    ws.cell(row, col, text).font = Font(name=HF, size=11, bold=True, color=NAVY)

def inp(ws, ref, val=None, fmt=None, wrap=False, align=None):
    c = ws[ref]
    if val is not None:
        c.value = val
    c.font = Font(name=BF, size=10, color=BLUE)
    c.fill = fill(INFILL)
    c.border = BOX
    c.alignment = Alignment(vertical="center", wrap_text=wrap, horizontal=align)
    if fmt:
        c.number_format = fmt
    return c

def fx(ws, ref, f, fmt=None, link=False, bold=False, size=10, color=None, align=None, wrap=False):
    c = ws[ref]
    c.value = f
    c.font = Font(name=BF, size=size, bold=bold, color=color or (GREEN if link else "000000"))
    c.border = BOX
    c.alignment = Alignment(vertical="center", horizontal=align, wrap_text=wrap)
    if fmt:
        c.number_format = fmt
    return c

def lab(ws, ref, text, bold=False, size=10, color="000000", italic=False, wrap=False, fnt=BF, border=True):
    c = ws[ref]
    c.value = text
    c.font = Font(name=fnt, size=size, bold=bold, color=color, italic=italic)
    c.alignment = Alignment(vertical="center", wrap_text=wrap)
    if border:
        c.border = BOX
    return c

def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v

def dv_list(ws, src, rng, prompt=None):
    dv = DataValidation(type="list", formula1=src, allow_blank=True)
    if prompt:
        dv.prompt, dv.showInputMessage = prompt, True
    ws.add_data_validation(dv)
    for part in rng.split():
        dv.add(part)

def note(ws, ref, text):
    ws[ref].comment = Comment(text, "2027 Plan")

D = lambda y, m, d: dt.date(y, m, d)

# ---------------------------------------------------------------- Settings
ws = S["Settings"]
title(ws, "Settings & Lists", 15, "Names, plan year and the dropdown lists used across the workbook. Edit the blue cells only.")
section(ws, 3, "THE BASICS", 2)
for r, (k, v, f) in enumerate([("Partner 1", "Breyon", None), ("Partner 2", "Ronica", None),
                               ("Plan Year", 2027, "0"), ("Annual Meeting Date", D(2026, 12, 27), DATE),
                               ("Giving / Tithe % of income", 0.10, "0%")], start=4):
    lab(ws, f"A{r}", k, bold=True)
    inp(ws, f"B{r}", v, f)
lab(ws, "A9", "Plan start (auto)", bold=True)
fx(ws, "B9", "=MAX(TODAY(),DATE(B6,1,1))", DATE)
note(ws, "B9", "Funds count months from today or Jan 1 of the plan year, whichever is later.")

AREAS = ["Financial", "Spiritual", "Marriage & Relationship", "Family & Kids", "Travel & Adventure",
         "Health & Wellness", "Career & Business", "Personal – Breyon", "Personal – Ronica", "Giving & Legacy"]
STATUS = ["Not Started", "On Track", "At Risk", "Behind", "Done"]
INC = ["Breyon Income", "Ronica Income", "Business Profit / Distributions", "Commissions & Bonuses",
       "Rental / Investment Income", "Other Income"]
EXP = ["Giving & Tithe", "Savings & Investing", "Sinking Funds", "Taxes Set-Aside", "Housing",
       "Utilities & Phone", "Transportation", "Groceries", "Dining & Date Nights", "Insurance",
       "Debt Payments", "Kids & Family", "Health & Fitness", "Personal Spending", "Subscriptions",
       "Travel", "Weddings & Events", "Education & College", "Gifts & Celebrations", "Miscellaneous"]
EVENTS = ["Family", "Financial", "Spiritual", "Travel", "Wedding / Celebration", "Birthday / Anniversary",
          "School / College", "Health", "Business", "Check-In"]
TRIPTYPES = ["Couple", "Family", "Spiritual / Retreat", "Business", "Solo", "Celebration"]
TRIPSTAT = ["Dreaming", "Planning", "Booked", "Done"]
lists = [("D", "Goal Areas", AREAS), ("E", "Owners", ["=$B$4", "=$B$5", "Both", "Family"]),
         ("F", "Goal Status", STATUS), ("G", "Income Categories", INC), ("H", "Outflow Categories", EXP),
         ("J", "Event Categories", EVENTS), ("K", "Type", ["Income", "Expense"]),
         ("M", "Trip Types", TRIPTYPES), ("N", "Trip Status", TRIPSTAT), ("O", "Yes / No", ["Yes", "No"])]
for col, h, vals in lists:
    hdr(ws, 3, ord(col) - 64, [h])
    for i, v in enumerate(vals):
        if isinstance(v, str) and v.startswith("="):
            fx(ws, f"{col}{4+i}", v)
        else:
            inp(ws, f"{col}{4+i}", v)
hdr(ws, 3, 9, ["All Categories (auto)"])
for i in range(6):
    fx(ws, f"I{4+i}", f"=G{4+i}")
for i in range(20):
    fx(ws, f"I{10+i}", f"=H{4+i}")
hdr(ws, 3, 12, ["Funds (auto)"])
for i in range(8):
    fx(ws, f"L{4+i}", f"=Funds!A{5+i}", link=True)
lab(ws, "A12", "Categories feed every dropdown. If you rename one here, rename it in Money Plan and Transactions too.",
    italic=True, color=GREY, border=False)
widths(ws, {"A": 28, "B": 16, "C": 3, "D": 24, "E": 12, "F": 13, "G": 28, "H": 22, "I": 28,
            "J": 22, "K": 10, "L": 32, "M": 18, "N": 12, "O": 9})
ws.freeze_panes = "A4"

# ---------------------------------------------------------------- College
ws = S["College"]
title(ws, "College Planner", 16, "Projected cost, savings goal and the monthly amount needed for each child. Totals flow to the Funds tab.")
hdr(ws, 5, 1, ["#", "Child's Name", "Current Age", "Years Until College", "College Start Year", "School Type",
               "Est. Annual Cost Today", "Years of School", "College Cost Inflation", "Projected Total Cost",
               "% We Plan to Cover", "Savings Goal", "Saved Today", "Expected Annual Return",
               "Monthly Savings Needed", "Notes (529, IUL, scholarships)"], height=44)
kids = [("Child 1", 14, "Public in-state", 24920), ("Child 2", 10, "Public in-state", 24920), ("Child 3", 6, "Public in-state", 24920)]
saved = [5000, 2000, 0]
for i, (nm, age, typ, cost) in enumerate(kids):
    r = 6 + i
    lab(ws, f"A{r}", i + 1)
    inp(ws, f"B{r}", nm); inp(ws, f"C{r}", age, "0")
    fx(ws, f"D{r}", f"=MAX(0,18-C{r})", "0")
    fx(ws, f"E{r}", f"=Settings!$B$6+D{r}", "0", link=True)
    inp(ws, f"F{r}", typ); inp(ws, f"G{r}", cost, CUR); inp(ws, f"H{r}", 4, "0"); inp(ws, f"I{r}", 0.04, "0.0%")
    fx(ws, f"J{r}", f"=G{r}*H{r}*(1+I{r})^D{r}", CUR)
    inp(ws, f"K{r}", 1, "0%")
    fx(ws, f"L{r}", f"=J{r}*K{r}", CUR, bold=True)
    inp(ws, f"M{r}", saved[i], CUR); inp(ws, f"N{r}", 0.06, "0.0%")
    fx(ws, f"O{r}", f"=IF(L{r}<=M{r}*(1+N{r})^D{r},0,-PMT(N{r}/12,MAX(1,D{r}*12),-M{r},L{r}))", CUR, bold=True)
    inp(ws, f"P{r}", "", wrap=True)
lab(ws, "A9", ""); lab(ws, "B9", "TOTAL", bold=True)
for c in "JLMO":
    fx(ws, f"{c}9", f"=SUM({c}6:{c}8)", CUR, bold=True)
lab(ws, "B11", "Example numbers — replace the child names, ages and costs with yours.", italic=True, color=GREY, border=False)
lab(ws, "B12", "Cost source: College Board, Trends in College Pricing 2024 — average published tuition, fees, room & board for 2024-25: "
    "public 4-year in-state ≈ $24,920; private nonprofit 4-year ≈ $58,600. Check current figures for your schools.",
    italic=True, color=GREY, border=False)
lab(ws, "B13", "Projected Total Cost is an estimate: today's annual cost × years × inflation compounded to the start year. "
    "Monthly Savings Needed assumes the Expected Annual Return on what you save.", italic=True, color=GREY, border=False)
widths(ws, {"A": 4, "B": 16, "C": 9, "D": 10, "E": 10, "F": 15, "G": 13, "H": 8, "I": 10, "J": 14,
            "K": 10, "L": 14, "M": 12, "N": 10, "O": 14, "P": 30})
ws.freeze_panes = "C6"

# ---------------------------------------------------------------- Wedding
ws = S["Wedding"]
title(ws, "Wedding & Big Celebration Planner", 9, "Budget by category, deposits and a timeline that dates itself from the event date. Duplicate this tab for a second event.")
section(ws, 3, "THE EVENT", 2)
for r, (k, v, f) in enumerate([("Event", "Wedding / Celebration (name it)", None), ("Event Date", D(2027, 10, 16), DATE),
                               ("Guest Count", 120, "0"), ("Total Budget", 35000, CUR),
                               ("% We Are Funding", 1, "0%")], start=4):
    lab(ws, f"A{r}", k, bold=True); inp(ws, f"B{r}", v, f)
lab(ws, "A9", "Cost per Guest", bold=True); fx(ws, "B9", "=IF(B6=0,\"\",B7/B6)", CUR)
section(ws, 3, "WHERE WE STAND", 2, col=4)
for r, (k, f) in enumerate([("Committed / contracted", "=D24"), ("Paid so far", "=E24"), ("Balance still due", "=F24"),
                            ("Budget not yet committed", "=B7-D24"), ("Saved in Wedding Fund", "=Funds!F7")], start=4):
    lab(ws, f"D{r}", k, bold=True)
    fx(ws, f"E{r}", f, CUR, link=(r == 8), bold=True)
hdr(ws, 11, 1, ["Category", "% of Budget", "Planned", "Actual / Contracted", "Deposit Paid", "Balance Due",
                "Payment Due Date", "Vendor", "Notes"])
wcats = [("Venue & Rentals", .30), ("Catering & Bar", .25), ("Photography & Video", .12), ("Attire & Beauty", .08),
         ("Flowers & Decor", .08), ("Music / DJ / Band", .06), ("Rings & Jewelry", .04), ("Invitations & Stationery", .02),
         ("Officiant & Ceremony", .01), ("Transportation", .01), ("Favors & Gifts", .01), ("Contingency", .02)]
for i, (k, p) in enumerate(wcats):
    r = 12 + i
    inp(ws, f"A{r}", k); inp(ws, f"B{r}", p, "0%")
    fx(ws, f"C{r}", f"=B{r}*$B$7", CUR)
    inp(ws, f"D{r}", None, CUR); inp(ws, f"E{r}", None, CUR)
    fx(ws, f"F{r}", f"=IF(D{r}=\"\",\"\",D{r}-E{r})", CUR)
    inp(ws, f"G{r}", None, DATE); inp(ws, f"H{r}", None); inp(ws, f"I{r}", None)
lab(ws, "A24", "TOTAL", bold=True)
fx(ws, "B24", "=SUM(B12:B23)", "0%", bold=True)
for c in "CDEF":
    fx(ws, f"{c}24", f"=SUM({c}12:{c}23)", CUR, bold=True)
lab(ws, "A25", "% split is a starting guide only — adjust to your priorities. Keep the total at 100%.", italic=True, color=GREY, border=False)
hdr(ws, 27, 1, ["Timeline Task", "Months Before", "Due Date", "Owner", "Done?"])
tasks = [("Set budget, vision & guest list", 12), ("Book venue", 12), ("Book photographer / videographer", 10),
         ("Book caterer", 9), ("Shop for attire", 9), ("Send save-the-dates", 8), ("Book music / DJ", 8),
         ("Florist & decor", 6), ("Send invitations", 3), ("Final headcount to caterer", 1), ("Final vendor payments", 0)]
for i, (t, m) in enumerate(tasks):
    r = 28 + i
    inp(ws, f"A{r}", t); inp(ws, f"B{r}", m, "0")
    fx(ws, f"C{r}", f"=IF(OR($B$5=\"\",B{r}=\"\"),\"\",EDATE($B$5,-B{r}))", DATE)
    inp(ws, f"D{r}", "Both"); inp(ws, f"E{r}", "No")
lab(ws, "A39", "Tasks complete", bold=True)
fx(ws, "B39", '=IFERROR(COUNTIF(E28:E38,"Yes")/COUNTA(A28:A38),0)', "0%", bold=True)
dv_list(ws, "=Settings!$E$4:$E$7", "D28:D38")
dv_list(ws, "=Settings!$O$4:$O$5", "E28:E38")
ws.conditional_formatting.add("A28:E38", FormulaRule(formula=['$E28="Yes"'], font=Font(color=GREY, strike=True)))
widths(ws, {"A": 30, "B": 26, "C": 13, "D": 22, "E": 13, "F": 12, "G": 14, "H": 20, "I": 26})

# ---------------------------------------------------------------- Travel
ws = S["Travel"]
title(ws, "Travel Planner", 17, "Every trip for the year with a full cost estimate. The total becomes the Travel Fund target.")
hdr(ws, 4, 1, ["Trip", "Destination", "Trip Type", "Who's Going", "Start Date", "End Date", "Nights",
               "Flights", "Lodging", "Food", "Activities", "Ground Transport", "Other", "Est. Total",
               "Actual Spent", "Over / (Under)", "Status"], height=36)
trips = [("Anniversary Getaway", "TBD – couples resort", "Couple", "Breyon & Ronica", D(2027, 5, 14), D(2027, 5, 18), [1200, 2000, 800, 500, 200, 0], "Planning"),
         ("Family Summer Vacation", "TBD", "Family", "Whole family", D(2027, 7, 10), D(2027, 7, 17), [3000, 3500, 1500, 1200, 600, 300], "Dreaming"),
         ("Spiritual Retreat / Conference", "TBD", "Spiritual / Retreat", "Breyon & Ronica", D(2027, 9, 9), D(2027, 9, 12), [800, 900, 400, 300, 150, 200], "Dreaming"),
         ("Holiday Travel – Family", "TBD", "Family", "Whole family", D(2027, 12, 22), D(2027, 12, 27), [2500, 1500, 600, 300, 300, 0], "Dreaming")]
for i in range(8):
    r = 5 + i
    t = trips[i] if i < len(trips) else None
    inp(ws, f"A{r}", t[0] if t else None); inp(ws, f"B{r}", t[1] if t else None)
    inp(ws, f"C{r}", t[2] if t else None); inp(ws, f"D{r}", t[3] if t else None)
    inp(ws, f"E{r}", t[4] if t else None, DATE); inp(ws, f"F{r}", t[5] if t else None, DATE)
    fx(ws, f"G{r}", f'=IF(OR(E{r}="",F{r}=""),"",F{r}-E{r})', "0")
    for j, c in enumerate("HIJKLM"):
        inp(ws, f"{c}{r}", t[6][j] if t else None, CUR)
    fx(ws, f"N{r}", f"=SUM(H{r}:M{r})", CUR, bold=True)
    inp(ws, f"O{r}", None, CUR)
    fx(ws, f"P{r}", f'=IF(O{r}="","",O{r}-N{r})', CUR)
    inp(ws, f"Q{r}", t[7] if t else None)
lab(ws, "A13", "TOTAL", bold=True)
for c in "GHIJKLMNO":
    fx(ws, f"{c}13", f"=SUM({c}5:{c}12)", "0" if c == "G" else CUR, bold=True)
fx(ws, "P13", '=IF(O13=0,"",O13-N13)', CUR, bold=True)
lab(ws, "A15", "Example trips — rename, re-date and re-price. Trip start dates appear automatically on Key Dates and the Calendar.",
    italic=True, color=GREY, border=False)
dv_list(ws, "=Settings!$M$4:$M$9", "C5:C12")
dv_list(ws, "=Settings!$N$4:$N$7", "Q5:Q12")
ws.conditional_formatting.add("P5:P13", FormulaRule(formula=['AND(ISNUMBER(P5),P5>0)'], font=Font(color="C00000", bold=True)))
widths(ws, {"A": 28, "B": 22, "C": 16, "D": 16, "E": 13, "F": 13, "G": 7, "H": 10, "I": 10, "J": 10,
            "K": 10, "L": 10, "M": 9, "N": 12, "O": 12, "P": 12, "Q": 11})
ws.freeze_panes = "B5"

# ---------------------------------------------------------------- Money Plan
ws = S["Money Plan"]
title(ws, "Money Plan — Monthly Budget Calculator", 12, "Give every dollar a job. When “Left to Assign” reads $0, the plan is balanced.")
lab(ws, "A3", "Blue cells are yours to edit. Example numbers are placeholders — replace them with your real take-home pay and bills.",
    italic=True, color="C00000", border=False)
section(ws, 4, "INCOME — monthly take-home", 7)
hdr(ws, 5, 1, ["Category", "Source", "Who", "Monthly", "Annual", "% of Income", "Notes"])
incs = [("Breyon Income", "Owner pay / salary", "Breyon", 12000), ("Ronica Income", "Take-home pay", "Ronica", 6500),
        ("Business Profit / Distributions", "FCFG profit distributions", "Breyon", 3000),
        ("Commissions & Bonuses", "Insurance commissions, bonuses", "Both", 1500),
        ("Rental / Investment Income", "", "Both", 0), ("Other Income", "", "Both", 0)]
for i, (c, s, w, a) in enumerate(incs):
    r = 6 + i
    inp(ws, f"A{r}", c); inp(ws, f"B{r}", s); inp(ws, f"C{r}", w); inp(ws, f"D{r}", a, CUR)
    fx(ws, f"E{r}", f"=D{r}*12", CUR); fx(ws, f"F{r}", f'=IF($D$12=0,"",D{r}/$D$12)', PCT); inp(ws, f"G{r}", "")
lab(ws, "A12", "TOTAL INCOME", bold=True)
for c in "BC":
    lab(ws, f"{c}12", "")
fx(ws, "D12", "=SUM(D6:D11)", CUR, bold=True); fx(ws, "E12", "=SUM(E6:E11)", CUR, bold=True)
fx(ws, "F12", '=IF(D12=0,"",1)', PCT, bold=True)

section(ws, 14, "GIVING · SAVING · SPENDING — monthly plan", 7)
hdr(ws, 15, 1, ["Category", "Line Item", "Who", "Monthly", "Annual", "% of Income", "Notes"])
lines = [("Giving & Tithe", "Tithe", "Both", "=Settings!$B$8*$D$12", "Auto: tithe % on Settings × income"),
         ("Giving & Tithe", "Offerings, missions & charity", "Both", 200, ""),
         ("Savings & Investing", "Retirement (Solo 401k / IRA)", "Both", 1500, ""),
         ("Savings & Investing", "IUL / cash-value life premium", "Breyon", 500, ""),
         ("Savings & Investing", "Brokerage / investing", "Both", 0, "")]
for k in range(8):
    lines.append(("Sinking Funds", f"=Funds!A{5+k}", "Both", [1000, 800, 1200, 300, 300, 200, 500, 300][k],
                  "Compare to “Monthly Needed” on Funds"))
lines += [("Taxes Set-Aside", "Quarterly estimated taxes", "Breyon", 2500, "1099 / business income"),
          ("Housing", "Mortgage / rent", "Both", 3200, ""), ("Housing", "Home maintenance & HOA", "Both", 250, ""),
          ("Utilities & Phone", "Electric, water, gas, internet, phones", "Both", 650, ""),
          ("Transportation", "Car payments", "Both", 750, ""), ("Transportation", "Gas, maintenance, tolls", "Both", 400, ""),
          ("Groceries", "Groceries & household", "Ronica", 1300, ""),
          ("Dining & Date Nights", "Dining out & date nights", "Both", 600, ""),
          ("Insurance", "Health insurance", "Both", 900, ""), ("Insurance", "Auto & home insurance", "Both", 380, ""),
          ("Insurance", "Term / whole life premiums", "Both", 250, ""),
          ("Debt Payments", "Credit cards & loans", "Both", 500, ""),
          ("Kids & Family", "School, activities, childcare", "Both", 700, ""),
          ("Health & Fitness", "Gym, wellness, medical", "Both", 250, ""),
          ("Personal Spending", "Breyon – personal (no questions asked)", "Breyon", 300, ""),
          ("Personal Spending", "Ronica – personal (no questions asked)", "Ronica", 300, ""),
          ("Subscriptions", "Streaming, apps, memberships", "Both", 150, ""),
          ("Gifts & Celebrations", "Birthdays, holidays, gifts", "Both", 250, ""),
          ("Miscellaneous", "Buffer for the unexpected", "Both", 270, "")]
EXP_FIRST = 16
for i, (c, item, w, a, n) in enumerate(lines):
    r = EXP_FIRST + i
    inp(ws, f"A{r}", c)
    if isinstance(item, str) and item.startswith("="):
        fx(ws, f"B{r}", item, link=True)
    else:
        inp(ws, f"B{r}", item)
    inp(ws, f"C{r}", w)
    if isinstance(a, str):
        fx(ws, f"D{r}", a, CUR, link=True)
    else:
        inp(ws, f"D{r}", a, CUR)
    fx(ws, f"E{r}", f"=D{r}*12", CUR); fx(ws, f"F{r}", f'=IF($D$12=0,"",D{r}/$D$12)', PCT)
    inp(ws, f"G{r}", n)
last_line = EXP_FIRST + len(lines) - 1
for r in range(last_line + 1, last_line + 7):  # spare rows
    for c in "ABCG":
        inp(ws, f"{c}{r}", None)
    inp(ws, f"D{r}", None, CUR)
    fx(ws, f"E{r}", f'=IF(D{r}="","",D{r}*12)', CUR); fx(ws, f"F{r}", f'=IF(OR(D{r}="",$D$12=0),"",D{r}/$D$12)', PCT)
EXP_LAST = last_line + 6
TOT = EXP_LAST + 1
lab(ws, f"A{TOT}", "TOTAL ASSIGNED", bold=True)
for c in "BCG":
    lab(ws, f"{c}{TOT}", "")
fx(ws, f"D{TOT}", f"=SUM(D{EXP_FIRST}:D{EXP_LAST})", CUR, bold=True)
fx(ws, f"E{TOT}", f"=SUM(E{EXP_FIRST}:E{EXP_LAST})", CUR, bold=True)
fx(ws, f"F{TOT}", f'=IF($D$12=0,"",D{TOT}/$D$12)', PCT, bold=True)
MPA = f"'Money Plan'!$A${EXP_FIRST}:$A${EXP_LAST}"
MPB = f"'Money Plan'!$B${EXP_FIRST}:$B${EXP_LAST}"
MPD = f"'Money Plan'!$D${EXP_FIRST}:$D${EXP_LAST}"
rngA, rngD = f"$A${EXP_FIRST}:$A${EXP_LAST}", f"$D${EXP_FIRST}:$D${EXP_LAST}"
dv_list(ws, "=Settings!$G$4:$G$9", "A6:A11")
dv_list(ws, "=Settings!$H$4:$H$23", f"A{EXP_FIRST}:A{EXP_LAST}")
dv_list(ws, "=Settings!$E$4:$E$7", f"C6:C11 C{EXP_FIRST}:C{EXP_LAST}")

hdr(ws, 4, 9, ["The Plan at a Glance", "Monthly", "Annual", "% of Income"])
summ = [("Total Monthly Income", "=D12"),
        ("Giving & Tithe", f'=SUMIF({rngA},"Giving & Tithe",{rngD})'),
        ("Savings & Investing", f'=SUMIF({rngA},"Savings & Investing",{rngD})'),
        ("Sinking Funds", f'=SUMIF({rngA},"Sinking Funds",{rngD})'),
        ("Taxes Set-Aside", f'=SUMIF({rngA},"Taxes Set-Aside",{rngD})'),
        ("Living Expenses", "=J11-J6-J7-J8-J9"),
        ("Total Assigned", f"=D{TOT}"),
        ("LEFT TO ASSIGN (goal: $0)", "=J5-J11")]
for i, (k, f) in enumerate(summ):
    r = 5 + i
    lab(ws, f"I{r}", k, bold=(r in (5, 11, 12)))
    fx(ws, f"J{r}", f, CUR, bold=True)
    fx(ws, f"K{r}", f"=J{r}*12", CUR)
    fx(ws, f"L{r}", f'=IF($J$5=0,"",J{r}/$J$5)', PCT)
lab(ws, "I13", "Savings Rate (savings + funds)", bold=True); fx(ws, "J13", '=IF(J5=0,0,(J7+J8)/J5)', "0.0%", bold=True)
lab(ws, "I14", "Giving Rate", bold=True); fx(ws, "J14", '=IF(J5=0,0,J6/J5)', "0.0%", bold=True)
ws.conditional_formatting.add("J12", FormulaRule(formula=["ROUND(J12,0)=0"], fill=fill("DFF0D8"), font=Font(color=GREEN, bold=True)))
ws.conditional_formatting.add("J12", FormulaRule(formula=["ROUND(J12,0)<>0"], fill=fill("F8D7DA"), font=Font(color="C00000", bold=True)))
note(ws, "J12", "Positive = money not yet given a job. Negative = you've planned more than you earn. Adjust until $0.")

hdr(ws, 16, 9, ["Category", "Monthly", "Annual", "% of Income"])
for i in range(20):
    r = 17 + i
    fx(ws, f"I{r}", f"=Settings!H{4+i}", link=True)
    fx(ws, f"J{r}", f"=SUMIF({rngA},I{r},{rngD})", CUR)
    fx(ws, f"K{r}", f"=J{r}*12", CUR)
    fx(ws, f"L{r}", f'=IF($J$5=0,"",J{r}/$J$5)', PCT)
lab(ws, "I37", "Travel, Weddings and College are paid from Sinking Funds — see the Funds tab.", italic=True, color=GREY, border=False)
widths(ws, {"A": 26, "B": 38, "C": 10, "D": 12, "E": 13, "F": 10, "G": 32, "H": 3, "I": 30, "J": 13, "K": 13, "L": 11})
ws.freeze_panes = "A6"

# ---------------------------------------------------------------- Funds
ws = S["Funds"]
title(ws, "Funds & Big Milestones", 13, "Sinking funds for the big things: emergencies, trips, weddings, college, home. Targets pull from their planning tabs.")
hdr(ws, 4, 1, ["Fund / Goal", "Target Amount", "Target Date", "Starting Balance", "Added This Year (from Transactions)",
               "Saved So Far", "Still Needed", "Months Left", "Monthly Needed", "Budgeted Monthly (Money Plan)",
               "Gap: Budgeted – Needed", "% Funded", "Notes"], height=44)
funds = [("Emergency Fund (6 months)", "=ROUND('Money Plan'!J10*6,-2)", D(2027, 12, 31), 10000, "6 × monthly living expenses"),
         ("2027 Travel Fund", "=Travel!N13", D(2027, 11, 1), 0, "Target = Travel tab total"),
         ("Wedding Fund", "=Wedding!B7*Wedding!B8", "=Wedding!B5", 0, "Target = Wedding budget × % we fund"),
         ("=\"College – \"&College!B6", "=College!L6", "=DATE(College!E6,8,1)", "=College!M6", "From College tab"),
         ("=\"College – \"&College!B7", "=College!L7", "=DATE(College!E7,8,1)", "=College!M7", "From College tab"),
         ("=\"College – \"&College!B8", "=College!L8", "=DATE(College!E8,8,1)", "=College!M8", "From College tab"),
         ("Home / Real Estate Down Payment", 50000, D(2028, 12, 31), 0, ""),
         ("Vehicle Fund", 15000, D(2027, 12, 31), 0, "")]
for i, (nm, tgt, dte, start, nt) in enumerate(funds):
    r = 5 + i
    (fx(ws, f"A{r}", nm, link=True) if str(nm).startswith("=") else inp(ws, f"A{r}", nm))
    (fx(ws, f"B{r}", tgt, CUR, link=True) if isinstance(tgt, str) else inp(ws, f"B{r}", tgt, CUR))
    (fx(ws, f"C{r}", dte, DATE, link=True) if isinstance(dte, str) else inp(ws, f"C{r}", dte, DATE))
    (fx(ws, f"D{r}", start, CUR, link=True) if isinstance(start, str) else inp(ws, f"D{r}", start, CUR))
    fx(ws, f"E{r}", f"=SUMIFS(Transactions!$F$5:$F$1004,Transactions!$G$5:$G$1004,A{r})", CUR, link=True)
    fx(ws, f"F{r}", f"=D{r}+E{r}", CUR, bold=True)
    fx(ws, f"G{r}", f"=MAX(0,B{r}-F{r})", CUR)
    fx(ws, f"H{r}", f'=IF(C{r}="","",MAX(1,(YEAR(C{r})-YEAR(Settings!$B$9))*12+MONTH(C{r})-MONTH(Settings!$B$9)+1))', "0")
    fx(ws, f"I{r}", f'=IF(H{r}="","",G{r}/H{r})', CUR, bold=True)
    fx(ws, f"J{r}", f"=SUMIF({MPB},A{r},{MPD})", CUR, link=True)
    fx(ws, f"K{r}", f'=IF(I{r}="","",J{r}-I{r})', CUR)
    fx(ws, f"L{r}", f'=IF(B{r}=0,0,MIN(1,F{r}/B{r}))', PCT, bold=True)
    inp(ws, f"M{r}", nt)
lab(ws, "A13", "TOTAL", bold=True)
for c in "BDEFGIJK":
    fx(ws, f"{c}13", f"=SUM({c}5:{c}12)", CUR, bold=True)
lab(ws, "C13", ""); lab(ws, "H13", "")
fx(ws, "L13", "=IF(B13=0,0,MIN(1,F13/B13))", PCT, bold=True)
ws.conditional_formatting.add("K5:K13", FormulaRule(formula=["AND(ISNUMBER(K5),K5<-0.5)"], font=Font(color="C00000", bold=True)))
ws.conditional_formatting.add("L5:L12", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=GOLD))
lab(ws, "A15", "How it works: log each transfer into a fund on Transactions with Category “Sinking Funds” and pick the fund in “Fund Link”. "
    "A red Gap means the Money Plan deposit is below what's needed to hit the date.", italic=True, color=GREY, border=False)
lab(ws, "A16", "College rows use simple division here; the College tab shows the lower monthly amount if the money is invested.",
    italic=True, color=GREY, border=False)
widths(ws, {"A": 32, "B": 13, "C": 13, "D": 12, "E": 16, "F": 13, "G": 13, "H": 9, "I": 12, "J": 15, "K": 13, "L": 12, "M": 32})
ws.freeze_panes = "B5"

# ---------------------------------------------------------------- Transactions
ws = S["Transactions"]
title(ws, "Transactions — Income & Spending Log", 8, "Log deposits and purchases weekly (or paste a bank export). Category drives the Monthly Tracker; Fund Link credits a fund.")
lab(ws, "A3", "Enter amounts as positive numbers. Rows marked EXAMPLE show the format — delete them before you start.", italic=True, color="C00000", border=False)
hdr(ws, 4, 1, ["Date", "Type", "Category", "Description", "Who", "Amount", "Fund Link (optional)", "Month (auto)"])
ex = [(D(2027, 1, 1), "Income", "Breyon Income", "EXAMPLE – owner pay", "Breyon", 6000, None),
      (D(2027, 1, 3), "Expense", "Giving & Tithe", "EXAMPLE – tithe", "Both", 600, None),
      (D(2027, 1, 5), "Expense", "Sinking Funds", "EXAMPLE – transfer to emergency fund", "Both", 1000, "Emergency Fund (6 months)"),
      (D(2027, 1, 8), "Expense", "Groceries", "EXAMPLE – groceries", "Ronica", 285.40, None)]
for r in range(5, 1005):
    e = ex[r - 5] if r - 5 < len(ex) else [None] * 7
    inp(ws, f"A{r}", e[0], DATE); inp(ws, f"B{r}", e[1]); inp(ws, f"C{r}", e[2]); inp(ws, f"D{r}", e[3])
    inp(ws, f"E{r}", e[4]); inp(ws, f"F{r}", e[5], CUR2); inp(ws, f"G{r}", e[6])
    fx(ws, f"H{r}", f'=IF(A{r}="","",IF(YEAR(A{r})=Settings!$B$6,MONTH(A{r}),""))', "0", color=GREY, align="center")
dv_list(ws, "=Settings!$K$4:$K$5", "B5:B1004")
dv_list(ws, "=Settings!$I$4:$I$29", "C5:C1004")
dv_list(ws, "=Settings!$E$4:$E$7", "E5:E1004")
dv_list(ws, "=Settings!$L$4:$L$11", "G5:G1004")
widths(ws, {"A": 13, "B": 10, "C": 28, "D": 40, "E": 10, "F": 13, "G": 32, "H": 9})
ws.freeze_panes = "A5"
ws.auto_filter.ref = "A4:H1004"

# ---------------------------------------------------------------- Monthly Tracker
ws = S["Monthly Tracker"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
title(ws, "Monthly Tracker — Plan vs. Actual", 18, "Actuals fill in automatically from Transactions. Projections come from the Money Plan.")
for i in range(12):
    c = ws.cell(3, 3 + i, i + 1)
    c.font = Font(name=BF, size=8, color=GREY); c.alignment = Alignment(horizontal="center")
hdr(ws, 4, 1, ["Category", "Monthly Plan"] + MONTHS + ["YTD Actual", "Annual Plan", "Plan Remaining", "% of Plan"])
T = "Transactions!$F$5:$F$1004", "Transactions!$C$5:$C$1004", "Transactions!$H$5:$H$1004"

def tracker_row(r, src_ref, plan_formula):
    fx(ws, f"A{r}", src_ref, link=True)
    fx(ws, f"B{r}", plan_formula, CUR, link=True)
    for m in range(12):
        col = CL(3 + m)
        fx(ws, f"{col}{r}", f"=SUMIFS({T[0]},{T[1]},$A{r},{T[2]},{col}$3)", CUR)
    fx(ws, f"O{r}", f"=SUM(C{r}:N{r})", CUR, bold=True)
    fx(ws, f"P{r}", f"=B{r}*12", CUR)
    fx(ws, f"Q{r}", f"=P{r}-O{r}", CUR)
    fx(ws, f"R{r}", f'=IF(P{r}=0,"",O{r}/P{r})', PCT)

section(ws, 5, "INCOME", 18)
for i in range(6):
    tracker_row(6 + i, f"=Settings!G{4+i}", f"=SUMIF('Money Plan'!$A$6:$A$11,A{6+i},'Money Plan'!$D$6:$D$11)")
lab(ws, "A12", "TOTAL INCOME", bold=True)
for c in ["B"] + [CL(3 + m) for m in range(12)] + ["O", "P", "Q"]:
    fx(ws, f"{c}12", f"=SUM({c}6:{c}11)", CUR, bold=True)
fx(ws, "R12", '=IF(P12=0,"",O12/P12)', PCT, bold=True)
section(ws, 14, "OUTFLOW — giving, saving & spending", 18)
for i in range(20):
    tracker_row(15 + i, f"=Settings!H{4+i}", f"=SUMIF({MPA},A{15+i},{MPD})")
lab(ws, "A35", "TOTAL OUTFLOW", bold=True)
for c in ["B"] + [CL(3 + m) for m in range(12)] + ["O", "P", "Q"]:
    fx(ws, f"{c}35", f"=SUM({c}15:{c}34)", CUR, bold=True)
fx(ws, "R35", '=IF(P35=0,"",O35/P35)', PCT, bold=True)
ws.conditional_formatting.add("Q15:Q34", FormulaRule(formula=["Q15<0"], font=Font(color="C00000", bold=True)))
ws.conditional_formatting.add("R15:R34", FormulaRule(formula=["AND(ISNUMBER(R15),R15>1)"], fill=fill("F8D7DA")))

hdr(ws, 37, 1, ["MONTHLY SUMMARY", ""] + MONTHS + ["Year", "", "", ""])
summary = [(38, "Projected Income", lambda c: "='Money Plan'!$J$5", "sum"),
           (39, "Actual Income", lambda c: f"={c}12", "sum"),
           (40, "Projected Outflow", lambda c: "='Money Plan'!$J$11", "sum"),
           (41, "Actual Outflow", lambda c: f"={c}35", "sum"),
           (42, "Actual Net (income – outflow)", lambda c: f"={c}39-{c}41", "sum"),
           (43, "Cumulative Net", lambda c: f"=SUM($C$42:{c}42)", "last"),
           (44, "Projected Cumulative Saved", lambda c: f"=('Money Plan'!$J$7+'Money Plan'!$J$8)*{c}$3", "last"),
           (45, "Actual Cumulative Saved", lambda c: f"=SUM($C$16:{c}17)", "last")]
for r, label, f, agg in summary:
    lab(ws, f"A{r}", label, bold=True); lab(ws, f"B{r}", "")
    for m in range(12):
        col = CL(3 + m)
        fx(ws, f"{col}{r}", f(col), CUR, link=("Money Plan" in f(col)))
    fx(ws, f"O{r}", f"=SUM(C{r}:N{r})" if agg == "sum" else f"=N{r}", CUR, bold=True)
lab(ws, "A47", "Travel, Weddings & Events and Education & College have no monthly plan because they're paid from Sinking Funds.",
    italic=True, color=GREY, border=False)
widths(ws, {"A": 30, "B": 12, **{CL(3 + m): 10 for m in range(12)}, "O": 12, "P": 12, "Q": 13, "R": 9})
ws.freeze_panes = "C5"

# ---------------------------------------------------------------- Goals
ws = S["Goals"]
title(ws, "2027 Goals — Every Area of Life", 18, "Set measurable goals, update “Current” monthly, and progress calculates itself. Green numbers link to other tabs.")
hdr(ws, 4, 1, ["#", "Area", "Goal", "Owner", "Why It Matters", "Measure", "Start", "Target", "Current", "Progress",
               "Target Qtr", "Status", "Next Action"], height=32)
G = [("Financial", "Fully fund our emergency fund", "Both", "Peace of mind; no debt when life happens", "$ saved", 0, "=Funds!B5", "=Funds!F5", "Q4", "On Track", "Automate a payday transfer"),
     ("Financial", "Pay off consumer debt", "Both", "Free up cash flow for investing", "$ paid off", 0, 15000, 0, "Q3", "Not Started", "List every balance & rate"),
     ("Financial", "Increase net worth", "Both", "Owning, not just earning", "$ increase", 0, 100000, 0, "Q4", "Not Started", "Build a net-worth statement"),
     ("Financial", "Max out retirement contributions", "Both", "Tax savings + long-term freedom", "$ contributed", 0, 23500, 0, "Q4", "Not Started", "Confirm 2027 limits with CPA"),
     ("Spiritual", "Read through the Bible together", "Both", "Grow together in faith", "chapters", 0, 1189, 0, "Q4", "Not Started", "Pick a reading plan"),
     ("Spiritual", "Weekly couples devotional & prayer", "Both", "Keep God at the center of our home", "weeks", 0, 48, 0, "Q4", "Not Started", "Set a standing time"),
     ("Spiritual", "Tithe faithfully every month", "Both", "First fruits", "months", 0, 12, "=COUNTIF('Monthly Tracker'!C15:N15,\">0\")", "Q4", "On Track", "Auto-give on payday"),
     ("Spiritual", "Serve together at church / community", "Both", "Faith in action", "hours", 0, 50, 0, "Q4", "Not Started", "Choose a ministry"),
     ("Marriage & Relationship", "Weekly date night", "Both", "Stay connected", "date nights", 0, 48, 0, "Q4", "Not Started", "Calendar them now"),
     ("Marriage & Relationship", "Hold all 4 quarterly check-ins", "Both", "Stay aligned all year", "check-ins", 0, 4, "=COUNTIF('Quarterly Check-Ins'!C6:F6,\"Yes\")", "Q4", "On Track", "Dates are on Key Dates"),
     ("Family & Kids", "Monthly family day / outing", "Both", "Memories with the kids", "outings", 0, 12, 0, "Q4", "Not Started", "Rotate who picks"),
     ("Family & Kids", "Fund college savings on schedule", "Both", "Kids graduate debt-free", "$ saved", 0, "=SUM(Funds!B8:B10)", "=SUM(Funds!F8:F10)", "Q4", "On Track", "Open / fund 529 accounts"),
     ("Family & Kids", "Plan & fund the wedding / celebration", "Both", "Celebrate without debt", "$ saved", 0, "=Funds!B7", "=Funds!F7", "Q3", "Not Started", "Set budget on Wedding tab"),
     ("Travel & Adventure", "Take every trip we planned", "Both", "Rest, adventure, memories", "trips taken", 0, "=COUNTA(Travel!A5:A12)", "=COUNTIF(Travel!Q5:Q12,\"Done\")", "Q4", "On Track", "Book the first trip"),
     ("Travel & Adventure", "Pay cash for all travel", "Both", "No vacation debt", "$ saved", 0, "=Funds!B6", "=Funds!F6", "Q4", "Not Started", "Start the travel transfer"),
     ("Health & Wellness", "Breyon: work out 3× per week", "Breyon", "Energy for the mission", "workouts", 0, 150, 0, "Q4", "Not Started", "Pick days & times"),
     ("Health & Wellness", "Ronica: work out 3× per week", "Ronica", "Energy & strength", "workouts", 0, 150, 0, "Q4", "Not Started", "Pick days & times"),
     ("Health & Wellness", "Annual physicals & wellness checks", "Both", "Stay ahead of it", "appointments", 0, 2, 0, "Q1", "Not Started", "Book both appointments"),
     ("Career & Business", "FCFG 2027 revenue goal", "Breyon", "Build the firm & our legacy", "$ revenue", 0, 500000, 0, "Q4", "Not Started", "Set quarterly targets"),
     ("Career & Business", "Ronica's career / business goal", "Ronica", "(Ronica to define)", "(define)", 0, 1, 0, "Q4", "Not Started", ""),
     ("Career & Business", "Add one new income stream", "Both", "Diversify income", "streams", 0, 1, 0, "Q3", "Not Started", "Brainstorm 3 options"),
     ("Personal – Breyon", "Read 24 books", "Breyon", "Keep growing", "books", 0, 24, 0, "Q4", "Not Started", "Build the reading list"),
     ("Personal – Breyon", "Breyon's personal goal #2", "Breyon", "(Breyon to define)", "(define)", 0, 1, 0, "Q4", "Not Started", ""),
     ("Personal – Ronica", "Ronica's personal goal #1", "Ronica", "(Ronica to define)", "(define)", 0, 1, 0, "Q4", "Not Started", ""),
     ("Personal – Ronica", "Ronica's personal goal #2", "Ronica", "(Ronica to define)", "(define)", 0, 1, 0, "Q4", "Not Started", ""),
     ("Giving & Legacy", "Finalize estate plan (wills, trust, POA, healthcare)", "Both", "Protect the family no matter what", "documents done", 0, 4, 0, "Q2", "Not Started", "Book estate attorney"),
     ("Giving & Legacy", "Review life insurance coverage", "Both", "Right protection for our income", "reviews", 0, 1, 0, "Q1", "Not Started", "Run a needs analysis"),
     ("Giving & Legacy", "Give to a cause we care about", "Both", "Generosity beyond the tithe", "$ given", 0, 5000, 0, "Q4", "Not Started", "Choose the cause")]
for i in range(60):
    r = 5 + i
    g = G[i] if i < len(G) else None
    lab(ws, f"A{r}", i + 1, color=GREY)
    vals = g if g else [None] * 11
    for c, v in zip("BCDEFGHI", vals[:8]):
        fmt = '#,##0' if c in "GHI" else None
        if isinstance(v, str) and v.startswith("="):
            fx(ws, f"{c}{r}", v, fmt, link=True)
        else:
            inp(ws, f"{c}{r}", v, fmt, wrap=(c in "CE"))
    fx(ws, f"J{r}", f'=IF(OR(C{r}="",H{r}="",I{r}=""),"",IF(H{r}=G{r},IF(I{r}>=H{r},1,0),MAX(0,MIN(1,(I{r}-G{r})/(H{r}-G{r})))))', "0%", bold=True, align="center")
    inp(ws, f"K{r}", vals[8], align="center"); inp(ws, f"L{r}", vals[9]); inp(ws, f"M{r}", vals[10], wrap=True)
ws.conditional_formatting.add("J5:J64", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=GOLD))
ws.conditional_formatting.add("L5:L64", FormulaRule(formula=['$L5="Done"'], fill=fill("DFF0D8")))
ws.conditional_formatting.add("L5:L64", FormulaRule(formula=['OR($L5="At Risk",$L5="Behind")'], fill=fill("F8D7DA")))
dv_list(ws, "=Settings!$D$4:$D$13", "B5:B64")
dv_list(ws, "=Settings!$E$4:$E$7", "D5:D64")
dv_list(ws, "=Settings!$F$4:$F$8", "L5:L64")
dv_list(ws, '"Q1,Q2,Q3,Q4"', "K5:K64")
hdr(ws, 4, 15, ["Area", "Goals", "Avg Progress", "Done"])
for i in range(10):
    r = 5 + i
    fx(ws, f"O{r}", f"=Settings!D{4+i}", link=True)
    fx(ws, f"P{r}", f"=COUNTIF($B$5:$B$64,O{r})", "0", align="center")
    fx(ws, f"Q{r}", f"=IFERROR(AVERAGEIF($B$5:$B$64,O{r},$J$5:$J$64),0)", "0%", bold=True, align="center")
    fx(ws, f"R{r}", f'=COUNTIFS($B$5:$B$64,O{r},$L$5:$L$64,"Done")', "0", align="center")
lab(ws, "O15", "OVERALL", bold=True)
fx(ws, "P15", "=SUM(P5:P14)", "0", bold=True, align="center")
fx(ws, "Q15", "=IFERROR(AVERAGE(J5:J64),0)", "0%", bold=True, align="center")
fx(ws, "R15", "=SUM(R5:R14)", "0", bold=True, align="center")
ws.conditional_formatting.add("Q5:Q15", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=GOLD))
lab(ws, "O17", "Starter goals are suggestions — rewrite, delete or add your own.", italic=True, color=GREY, border=False)
widths(ws, {"A": 4, "B": 21, "C": 34, "D": 9, "E": 30, "F": 13, "G": 8, "H": 10, "I": 10, "J": 11,
            "K": 8, "L": 11, "M": 26, "N": 3, "O": 24, "P": 8, "Q": 12, "R": 7})
for r in range(5, 33):
    ws.row_dimensions[r].height = 30
ws.freeze_panes = "D5"

# ---------------------------------------------------------------- Quarterly
ws = S["Quarterly Check-Ins"]
title(ws, "Quarterly Check-Ins", 6, "60 minutes, four times a year. Numbers fill in from the Monthly Tracker — you bring the conversation.")
hdr(ws, 4, 1, ["", "", "Q1", "Q2", "Q3", "Q4"])
lab(ws, "A5", "Check-in date", bold=True); lab(ws, "B5", "")
for c, d in zip("CDEF", [D(2027, 3, 27), D(2027, 6, 26), D(2027, 9, 25), D(2027, 12, 18)]):
    inp(ws, f"{c}5", d, DATE, align="center")
lab(ws, "A6", "Completed?", bold=True); lab(ws, "B6", "")
for c in "CDEF":
    inp(ws, f"{c}6", "No", align="center")
dv_list(ws, "=Settings!$O$4:$O$5", "C6:F6")
qcols = {"C": ("C", "E"), "D": ("F", "H"), "E": ("I", "K"), "F": ("L", "N")}
rows = [(7, "Income — projected", lambda a, b: "='Money Plan'!$J$5*3"),
        (8, "Income — actual", lambda a, b: f"=SUM('Monthly Tracker'!{a}12:{b}12)"),
        (9, "Outflow — actual", lambda a, b: f"=SUM('Monthly Tracker'!{a}35:{b}35)"),
        (10, "Net — actual", None),
        (11, "Saved & invested — actual", lambda a, b: f"=SUM('Monthly Tracker'!{a}16:{b}17)")]
for r, label, f in rows:
    lab(ws, f"A{r}", label, bold=True); lab(ws, f"B{r}", "")
    for c, (a, b) in qcols.items():
        if f:
            fx(ws, f"{c}{r}", f(a, b), CUR, link=True)
        else:
            fx(ws, f"{c}{r}", f"={c}8-{c}9", CUR, bold=True)
lab(ws, "A12", "Overall goal progress (today)", bold=True); lab(ws, "B12", "")
fx(ws, "C12", "=Goals!Q15", "0%", link=True, bold=True)
prompts = ["Our wins this quarter", "What slipped — and why", "Money: on plan? what changes?",
           "Goals: what we're adjusting", "Breyon's focus next quarter", "Ronica's focus next quarter",
           "Upcoming: trips, weddings, school dates", "Gratitude & prayer requests", "How we'll celebrate"]
for i, p in enumerate(prompts):
    r = 14 + i
    lab(ws, f"A{r}", p, bold=True, wrap=True); lab(ws, f"B{r}", "")
    ws.merge_cells(f"A{r}:B{r}")
    for c in "CDEF":
        inp(ws, f"{c}{r}", None, wrap=True)
    ws.row_dimensions[r].height = 60
section(ws, 13, "THE CONVERSATION", 6)
widths(ws, {"A": 28, "B": 4, "C": 34, "D": 34, "E": 34, "F": 34})
ws.freeze_panes = "C5"

# ---------------------------------------------------------------- Key Dates
ws = S["Key Dates"]
title(ws, "Key Dates — Our 2027 Calendar", 7, "Every date that matters. Trips, the wedding and check-ins link in automatically; add birthdays, school and church dates.")
hdr(ws, 4, 1, ["Date", "Event", "Category", "Who", "Est. Cost", "Notes", "sort key"])
KD = [(D(2027, 1, 1), "New Year — kick off our 2027 plan", "Family", "Both"),
      (D(2027, 1, 15), "Q4 2026 estimated tax payment due", "Financial", "Breyon")]
KD += [(f"='Quarterly Check-Ins'!{c}5", f"Q{i+1} Check-In" + (" + 2028 Annual Strategy Meeting" if i == 3 else ""), "Check-In", "Both")
       for i, c in enumerate("CDEF")]
KD += [(D(2027, 3, 28), "Easter Sunday", "Spiritual", "Family"),
       (D(2027, 4, 15), "Tax Day + Q1 estimated taxes due", "Financial", "Breyon"),
       (D(2027, 5, 9), "Mother's Day", "Family", "Family"),
       (D(2027, 6, 15), "Q2 estimated taxes due", "Financial", "Breyon"),
       (D(2027, 6, 20), "Father's Day", "Family", "Family"),
       (D(2027, 9, 15), "Q3 estimated taxes due", "Financial", "Breyon"),
       (D(2027, 11, 25), "Thanksgiving", "Family", "Family"),
       (D(2027, 12, 25), "Christmas", "Spiritual", "Family"),
       ("=Wedding!B5", "=Wedding!B4", "Wedding / Celebration", "Both")]
KD += [(f'=IF(Travel!E{5+i}="","",Travel!E{5+i})', f'=IF(Travel!A{5+i}="","",Travel!A{5+i})', "Travel", "Both") for i in range(8)]
KD += [(None, "Our Anniversary — add the date", "Birthday / Anniversary", "Both"),
       (None, "Breyon's Birthday — add the date", "Birthday / Anniversary", "Breyon"),
       (None, "Ronica's Birthday — add the date", "Birthday / Anniversary", "Ronica"),
       (None, "Kids' birthdays — add a row for each", "Birthday / Anniversary", "Family"),
       (None, "Graduations / back-to-school — add dates", "School / College", "Family"),
       (None, "Church events, retreats, conferences — add dates", "Spiritual", "Both")]
for i in range(100):
    r = 5 + i
    k = KD[i] if i < len(KD) else (None, None, None, None)
    d, ev, cat, who = k
    (fx(ws, f"A{r}", d, DATE, link=True) if isinstance(d, str) else inp(ws, f"A{r}", d, DATE))
    (fx(ws, f"B{r}", ev, link=True) if isinstance(ev, str) and ev.startswith("=") else inp(ws, f"B{r}", ev))
    inp(ws, f"C{r}", cat); inp(ws, f"D{r}", who); inp(ws, f"E{r}", None, CUR); inp(ws, f"F{r}", None)
    fx(ws, f"G{r}", f'=IF(ISNUMBER(A{r}),A{r}+ROW()/100000,"")', "0.00000", color=GREY)
dv_list(ws, "=Settings!$J$4:$J$13", "C5:C104")
dv_list(ws, "=Settings!$E$4:$E$7", "D5:D104")
widths(ws, {"A": 14, "B": 46, "C": 22, "D": 10, "E": 11, "F": 34, "G": 10})
ws.column_dimensions["G"].hidden = True
ws.freeze_panes = "A5"
KDA = "'Key Dates'!$A$5:$A$104"
KDG = "'Key Dates'!$G$5:$G$104"

# ---------------------------------------------------------------- Calendar
ws = S["Calendar"]
title(ws, "2027 at a Glance", 28, "Gold days have something on Key Dates. Add events there and the calendar lights up.")
MN = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
for m in range(12):
    bi, bj = divmod(m, 3)
    r0, c0 = 4 + bi * 9, 1 + bj * 8
    for c in range(c0, c0 + 7):
        ws.cell(r0, c).fill = fill(NAVY)
    t = ws.cell(r0, c0, f'="{MN[m]}  "&Settings!$B$6')
    t.font = Font(name=HF, size=11, bold=True, color=GOLD); t.alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=r0, start_column=c0, end_row=r0, end_column=c0 + 6)
    for d, w in enumerate("SMTWTFS"):
        c = ws.cell(r0 + 1, c0 + d, w)
        c.font = Font(name=BF, size=9, bold=True, color=NAVY); c.fill = fill(CREAM)
        c.alignment = Alignment(horizontal="center")
    F = f"DATE(Settings!$B$6,{m+1},1)"
    for w in range(6):
        for d in range(7):
            k = w * 7 + d
            c = ws.cell(r0 + 2 + w, c0 + d, f"=IF(MONTH({F}-WEEKDAY({F})+1+{k})={m+1},{F}-WEEKDAY({F})+1+{k},\"\")")
            c.number_format = "d"; c.font = Font(name=BF, size=9, color=NAVY if d not in (0, 6) else GREY)
            c.alignment = Alignment(horizontal="center")
ws.conditional_formatting.add("A4:W39", FormulaRule(formula=[f"AND(ISNUMBER(A4),COUNTIF({KDA},A4)>0)"],
                                                     fill=fill(GOLD), font=Font(color=NAVY, bold=True)))
for c in range(1, 24):
    ws.column_dimensions[CL(c)].width = 2.5 if c % 8 == 0 else 4.6
hdr(ws, 4, 26, ["Month", "# Events", "Est. Cost"])
for m in range(12):
    r = 5 + m
    lab(ws, f"Z{r}", MONTHS[m], bold=True)
    rng = f'{KDA},">="&DATE(Settings!$B$6,{m+1},1),{KDA},"<"&DATE(Settings!$B$6,{m+2},1)'
    fx(ws, f"AA{r}", f"=COUNTIFS({rng})", "0", align="center")
    fx(ws, f"AB{r}", f"=SUMIFS('Key Dates'!$E$5:$E$104,{rng})", CUR)
lab(ws, "Z17", "Year", bold=True); fx(ws, "AA17", "=SUM(AA5:AA16)", "0", bold=True, align="center"); fx(ws, "AB17", "=SUM(AB5:AB16)", CUR, bold=True)
widths(ws, {"X": 2, "Y": 2, "Z": 10, "AA": 10, "AB": 12})

# ---------------------------------------------------------------- Meeting Worksheet
ws = S["Meeting Worksheet"]
title(ws, "Annual Strategy Meeting Worksheet", 5, "Answer separately first, then compare and agree. Pairs with the 5-step PDF guide.")
hdr(ws, 4, 1, ["Step", "Question", "=Settings!B4", "=Settings!B5", "What We Agreed"])
steps = [("1 · LOOK BACK", ["What were our 3 biggest wins of 2026?", "What didn't go as planned — and what did it teach us?",
                            "What did we learn about our money this year?", "What are we most grateful for?",
                            "What do we want to stop, start and keep doing?"]),
         ("2 · DREAM & DECIDE", ["If 2027 were our best year ever, what happened?", "Our word or theme for 2027",
                                 "My top 3 personal goals", "Our top 3 shared goals",
                                 "Spiritually, where do we want to grow?", "What's one thing just for me this year?"]),
         ("3 · MONEY PLAN", ["Our income target for 2027", "Savings rate we're committing to",
                             "Big-ticket items we're funding (weddings, college, travel, home)",
                             "Debt we're eliminating — and by when", "Personal “no questions asked” money each month",
                             "Where are we giving beyond the tithe?"]),
         ("4 · CALENDAR", ["Trips we're taking — where and when", "Family events: weddings, graduations, birthdays",
                           "Spiritual events: retreats, conferences, serving", "Rest: non-negotiable days off & date nights",
                           "Busy seasons at work we need to plan around"]),
         ("5 · COMMIT", ["Our top 3 priorities for the year (if nothing else, these)", "Quarterly check-in dates locked",
                         "How I'll support you this year", "How we'll celebrate when we hit our goals"])]
r = 5
for step, qs in steps:
    section(ws, r, step, 5); r += 1
    for q in qs:
        lab(ws, f"A{r}", "", border=True); lab(ws, f"B{r}", q, wrap=True, bold=True)
        for c in "CDE":
            inp(ws, f"{c}{r}", None, wrap=True)
        ws.row_dimensions[r].height = 48
        r += 1
r += 1
section(ws, r, "LIFE WHEEL — rate each area 1–10 for 2026, then set a 2027 target", 5); r += 1
hdr(ws, r, 1, ["", "Area", "=Settings!B4&\" (1–10)\"", "=Settings!B5&\" (1–10)\"", "Average → 2027 Target"]); r += 1
wheel_start = r
for i in range(10):
    lab(ws, f"A{r}", ""); fx(ws, f"B{r}", f"=Settings!D{4+i}", link=True)
    inp(ws, f"C{r}", None, "0", align="center"); inp(ws, f"D{r}", None, "0", align="center")
    fx(ws, f"E{r}", f'=IF(COUNT(C{r}:D{r})=0,"",AVERAGE(C{r}:D{r}))', "0.0", align="center")
    r += 1
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="10", allow_blank=True)
ws.add_data_validation(dv); dv.add(f"C{wheel_start}:D{r-1}")
widths(ws, {"A": 4, "B": 44, "C": 36, "D": 36, "E": 36})
ws.freeze_panes = "C5"

# ---------------------------------------------------------------- Dashboard
ws = S["Dashboard"]
title(ws, '=Settings!B4&" & "&Settings!B5&"  ·  "&Settings!B6&" Strategy Dashboard"', 16,
      "Protection · Structure · Leverage · Scale — at home. Plan on purpose, review quarterly, finish strong.")
tiles = [(4, "A", "MONTHLY INCOME PLAN", "='Money Plan'!J5", CUR, '="Annual: "&TEXT(\'Money Plan\'!J5*12,"$#,##0")'),
         (4, "D", "SAVINGS RATE", "='Money Plan'!J13", "0%", '=TEXT(\'Money Plan\'!J7+\'Money Plan\'!J8,"$#,##0")&" / month saved & funded"'),
         (4, "G", "LEFT TO ASSIGN", "='Money Plan'!J12", CUR, '="Zero-based goal: $0"'),
         (4, "J", "GOAL PROGRESS", "=Goals!Q15", "0%", '=Goals!R15&" of "&Goals!P15&" goals done"'),
         (8, "A", "YTD INCOME (ACTUAL)", "='Monthly Tracker'!O12", CUR, '="Plan: "&TEXT(\'Money Plan\'!J5*12,"$#,##0")&" / yr"'),
         (8, "D", "YTD OUTFLOW (ACTUAL)", "='Monthly Tracker'!O35", CUR, '="Giving + saving + spending"'),
         (8, "G", "YTD NET", "='Monthly Tracker'!O42", CUR, '="Income minus outflow"'),
         (8, "J", "BIG-GOAL FUNDS", "=Funds!L13", "0%", '=TEXT(Funds!F13,"$#,##0")&" of "&TEXT(Funds!B13,"$#,##0")&" saved"')]
for row, col, label, f, fmt, sub in tiles:
    c0 = ord(col) - 64
    for rr in range(row, row + 3):
        for cc in range(c0, c0 + 3):
            x = ws.cell(rr, cc)
            x.fill = fill(CREAM if rr != row else NAVY)
    a = ws.cell(row, c0, label); a.font = Font(name=HF, size=9, bold=True, color=GOLD); a.alignment = Alignment(horizontal="center", vertical="center")
    b = ws.cell(row + 1, c0, f); b.font = Font(name=HF, size=22, bold=True, color=NAVY); b.number_format = fmt
    b.alignment = Alignment(horizontal="center", vertical="center")
    s = ws.cell(row + 2, c0, sub); s.font = Font(name=BF, size=9, italic=True, color=GREY); s.alignment = Alignment(horizontal="center", vertical="center")
    for rr in range(row, row + 3):
        ws.merge_cells(start_row=rr, start_column=c0, end_row=rr, end_column=c0 + 2)
    ws.row_dimensions[row + 1].height = 36
ws.conditional_formatting.add("G5", FormulaRule(formula=["ROUND(G5,0)<>0"], font=Font(name=HF, size=22, bold=True, color="C00000")))
# upcoming
for c in range(14, 17):
    ws.cell(3, c).fill = fill(NAVY)
ws.cell(3, 14, "NEXT UP ON OUR CALENDAR").font = Font(name=HF, size=11, bold=True, color=GOLD)
ws.merge_cells("N3:P3")
hdr(ws, 4, 14, ["Date", "Event", "Category"], height=20)
for k in range(1, 13):
    r = 4 + k
    ws[f"R{r}"] = f'=IFERROR(SMALL({KDG},COUNTIF({KDG},"<"&TODAY())+{k}),"")'
    fx(ws, f"N{r}", f'=IF(R{r}="","",INDEX({KDA},MATCH(R{r},{KDG},0)))', DATE, link=True)
    fx(ws, f"O{r}", f"=IF(R{r}=\"\",\"\",INDEX('Key Dates'!$B$5:$B$104,MATCH(R{r},{KDG},0)))", link=True)
    fx(ws, f"P{r}", f"=IF(R{r}=\"\",\"\",INDEX('Key Dates'!$C$5:$C$104,MATCH(R{r},{KDG},0)))", link=True)
ws.column_dimensions["R"].hidden = True
widths(ws, {**{CL(c): 10.5 for c in range(1, 13)}, "M": 3, "N": 13, "O": 38, "P": 20})

def style_chart(ch, ttl):
    ch.title = ttl
    ch.roundedCorners = False
    if ch.legend is not None:
        ch.legend.overlay = False
    ch.title.overlay = False

# Chart 1: goal progress by area
gw = S["Goals"]
c1 = BarChart(); c1.type = "bar"; c1.style = 10
c1.add_data(Reference(gw, min_col=17, min_row=4, max_row=14), titles_from_data=True)
c1.set_categories(Reference(gw, min_col=15, min_row=5, max_row=14))
c1.y_axis.scaling.min = 0; c1.y_axis.scaling.max = 1; c1.y_axis.number_format = "0%"
c1.x_axis.delete = False; c1.y_axis.delete = False; c1.legend = None
c1.series[0].graphicalProperties.solidFill = NAVY; c1.series[0].graphicalProperties.line.solidFill = NAVY
c1.x_axis.scaling.orientation = "maxMin"
style_chart(c1, "Goal Progress by Area"); c1.width, c1.height = 13.5, 9
ws.add_chart(c1, "A12")

# Chart 2: plan allocation doughnut
mp = S["Money Plan"]
c2 = DoughnutChart(); c2.holeSize = 55
c2.add_data(Reference(mp, min_col=10, min_row=6, max_row=10), titles_from_data=False)
c2.set_categories(Reference(mp, min_col=9, min_row=6, max_row=10))
c2.series[0].tx = None
for idx, col in enumerate([GOLD, NAVY, "3E5C8A", "8C7A4A", "D9CFB5"]):
    pt = DataPoint(idx=idx); pt.graphicalProperties.solidFill = col; c2.series[0].dPt.append(pt)
c2.dataLabels = DataLabelList(); c2.dataLabels.showPercent = True
c2.dataLabels.showVal = False; c2.dataLabels.showCatName = False; c2.dataLabels.showSerName = False; c2.dataLabels.showLegendKey = False
style_chart(c2, "Where Every Dollar Goes (Monthly Plan)"); c2.legend.position = "r"; c2.width, c2.height = 13.5, 9
ws.add_chart(c2, "G12")

# Chart 3: monthly projected vs actual
mt = S["Monthly Tracker"]
c3 = BarChart(); c3.type = "col"; c3.grouping = "clustered"
for r, nm, col in [(38, "Projected Income", "D9CFB5"), (39, "Actual Income", GOLD), (41, "Actual Outflow", NAVY)]:
    s = Series(Reference(mt, min_col=3, max_col=14, min_row=r), title=nm)
    s.graphicalProperties.solidFill = col; s.graphicalProperties.line.solidFill = col
    c3.series.append(s)
c3.set_categories(Reference(mt, min_col=3, max_col=14, min_row=4))
c3.y_axis.number_format = "$#,##0"; c3.x_axis.delete = False; c3.y_axis.delete = False
style_chart(c3, "Monthly Cash Flow — Plan vs. Actual"); c3.legend.position = "b"; c3.width, c3.height = 13.5, 9
ws.add_chart(c3, "A31")

# Chart 4: funds % funded
fw = S["Funds"]
c4 = BarChart(); c4.type = "bar"
c4.add_data(Reference(fw, min_col=12, min_row=4, max_row=12), titles_from_data=True)
c4.set_categories(Reference(fw, min_col=1, min_row=5, max_row=12))
c4.y_axis.scaling.min = 0; c4.y_axis.scaling.max = 1; c4.y_axis.number_format = "0%"
c4.x_axis.delete = False; c4.y_axis.delete = False; c4.legend = None; c4.x_axis.scaling.orientation = "maxMin"
c4.series[0].graphicalProperties.solidFill = GOLD; c4.series[0].graphicalProperties.line.solidFill = GOLD
style_chart(c4, "Big Goals — % Funded"); c4.width, c4.height = 13.5, 9
ws.add_chart(c4, "G31")

# Chart 5: cumulative savings
c5 = LineChart()
for r, nm, col in [(44, "Projected Cumulative Saved", "D9CFB5"), (45, "Actual Cumulative Saved", NAVY)]:
    s = Series(Reference(mt, min_col=3, max_col=14, min_row=r), title=nm)
    s.graphicalProperties.line.solidFill = col; s.graphicalProperties.line.width = 28000; s.smooth = False
    c5.series.append(s)
c5.set_categories(Reference(mt, min_col=3, max_col=14, min_row=4))
c5.y_axis.number_format = "$#,##0"; c5.x_axis.delete = False; c5.y_axis.delete = False
style_chart(c5, "Savings Built — Plan vs. Actual"); c5.legend.position = "b"; c5.width, c5.height = 14.5, 9
ws.add_chart(c5, "N19")

# ---------------------------------------------------------------- Start Here
ws = S["Start Here"]
title(ws, '="The "&Settings!B6&" Annual Strategy Meeting  ·  "&Settings!B4&" & "&Settings!B5', 6,
      "Our money, travel, family, faith, work — and what we each want for ourselves. Planned on purpose.")
section(ws, 4, "HOW TO USE THIS WORKBOOK", 6)
howto = [("1", "Settings", "Confirm names, plan year and giving %. Everything else keys off this tab."),
         ("2", "Meeting Worksheet", "Work through the 5 steps together (pairs with the PDF guide). Answer separately, then agree."),
         ("3", "Goals", "Turn the conversation into measurable goals in every area. Update “Current” once a month."),
         ("4", "Money Plan", "Give every dollar a job until “Left to Assign” reads $0."),
         ("5", "Travel · Wedding · College", "Price the big-ticket items. Their totals become fund targets automatically."),
         ("6", "Funds", "See the monthly amount each big goal needs vs. what the Money Plan is setting aside."),
         ("7", "Key Dates · Calendar", "Put trips, the wedding, birthdays, school and church dates on one calendar."),
         ("8", "Transactions", "Log income and spending weekly. The Monthly Tracker and Dashboard update themselves."),
         ("9", "Quarterly Check-Ins", "Every 90 days: review the numbers, celebrate wins, adjust the plan."),
         ("10", "Dashboard", "One-page view of the whole year. Open it first at every check-in.")]
hdr(ws, 5, 1, ["Step", "Tab", "What to do"])
ws.merge_cells("C5:F5")
for i, (n, t, d) in enumerate(howto):
    r = 6 + i
    lab(ws, f"A{r}", n, bold=True, color=GOLD, fnt=HF, size=12)
    ws[f"A{r}"].alignment = Alignment(horizontal="center", vertical="center")
    lab(ws, f"B{r}", t, bold=True, color=NAVY, fnt=HF)
    lab(ws, f"C{r}", d, wrap=True); ws.merge_cells(f"C{r}:F{r}")
    ws.row_dimensions[r].height = 26
section(ws, 17, "HOW THE PIECES CONNECT", 6)
lab(ws, "A18", "Travel / Wedding / College  →  Funds targets  →  Money Plan monthly deposits  →  Transactions  →  Monthly Tracker  →  Dashboard",
    bold=True, color=NAVY, fnt=HF, border=False)
lab(ws, "A19", "Goals pull live numbers from Funds, Travel, the Monthly Tracker and Check-Ins, so progress moves as you log activity.",
    italic=True, color=GREY, border=False)
section(ws, 21, "CELL LEGEND", 6)
inp(ws, "A22", "123"); lab(ws, "B22", "Blue on cream — type here. Your inputs.", border=False)
fx(ws, "A23", "123", link=True); lab(ws, "B23", "Green — pulled from another tab. Change it at the source.", border=False)
fx(ws, "A24", "123"); lab(ws, "B24", "Black — calculated. Leave these alone.", border=False)
for r in (22, 23, 24):
    ws[f"A{r}"].alignment = Alignment(horizontal="center")
section(ws, 26, "BEFORE YOU START", 6)
for i, t in enumerate(["All dollar amounts, goals, children's names and dates are EXAMPLES — replace them with yours.",
                       "Delete the four EXAMPLE rows on Transactions before logging real activity.",
                       "Works in Excel, Google Sheets and Apple Numbers. Charts and dropdowns carry over; colors may vary slightly in Numbers.",
                       "Not tax, legal or investment advice — confirm contribution limits and tax deadlines with your CPA."]):
    lab(ws, f"A{27+i}", "•", bold=True, color=GOLD, border=False)
    lab(ws, f"B{27+i}", t, border=False)
widths(ws, {"A": 7, "B": 28, "C": 30, "D": 30, "E": 30, "F": 30})

wb.active = 0
wb.save(OUT)
print("saved", OUT)
