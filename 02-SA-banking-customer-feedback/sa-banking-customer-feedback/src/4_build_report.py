"""Step 4: build report/project_report.pdf. The figures are calculated from the CSV files.

Run from the project folder:  python src/4_build_report.py
The wording is fixed, so read it again if the data ever changes.
"""
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table

PROJECT = Path(__file__).resolve().parents[1]
ACCESS = ["Login & verification", "App won't open or crashes", "Install, update & device"]
VAGUE = "No specific issue given"

BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=11, leading=15.5, spaceAfter=7)
HEADING = ParagraphStyle("heading", fontName="Helvetica-Bold", fontSize=13.5, leading=18, spaceBefore=9, spaceAfter=5)
TITLE = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=20, leading=25)
NOTE = ParagraphStyle("note", parent=BODY, textColor=colors.HexColor("#62615c"), spaceAfter=10)

# ---------- Figures ----------
reviews = pd.read_csv(PROJECT / "data" / "customer_feedback.csv", parse_dates=["Review_Date"])
reviews["Low"] = reviews["Star_Rating"] <= 2
reviews["Access"] = reviews["Issue_Category"].isin(ACCESS)
low = reviews[reviews["Low"]]
issues = low["Issue_Category"].value_counts()
access = int(low["Access"].sum())
vague = int(issues[VAGUE])

banks = reviews.groupby("Bank").agg(
    rating=("Star_Rating", "mean"), low=("Low", "sum"), rate=("Low", "mean"), access=("Access", "sum"))
banks["access_share"] = banks["access"] / banks["low"]
others = banks.drop("Bank D")["rate"]

shared = reviews[reviews["Review_Date"].between("2026-11-28", "2026-12-15")]
shared_rate = shared.groupby("Bank")["Low"].mean()
shared_d = int((shared["Bank"] == "Bank D").sum())

check = pd.read_csv(PROJECT / "data" / "label_check.csv")
read_access, rule_access = check["Read_Label"].isin(ACCESS), check["Rule_Label"].isin(ACCESS)
matches = int((check["Match"] == "Yes").sum())
access_matches = int((read_access == rule_access).sum())

# ---------- Page content ----------
rows = [
    ["", *banks.index],
    ["Average rating", *[f"{v:.2f}" for v in banks["rating"]]],
    ["Low-star rate", *[f"{v:.1%}" for v in banks["rate"]]],
    ["App access complaints", *[str(v) for v in banks["access"]]],
    ["Access share of complaints", *[f"{v:.0%}" for v in banks["access_share"]]],
]
bank_table = Table(rows, colWidths=[165] + [64] * 5)
bank_table.setStyle([
    ("FONT", (0, 0), (-1, -1), "Helvetica", 10.5),
    ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 10.5),
    ("LINEBELOW", (0, 0), (-1, 0), 0.8, colors.black),
    ("LINEBELOW", (0, 1), (-1, -1), 0.3, colors.HexColor("#d5d4cf")),
    ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
])


def text(content, style=BODY):
    return Paragraph(content, style)


story = [
    text("What drives low ratings for South African banking apps", TITLE),
    text(f"Case study of {len(reviews):,} public Google Play reviews, 25 September to 16 December 2026", NOTE),
    text(f"<b>About half of all complaints ({access} of {len(low)}, {access / len(low):.0%}) are about getting into "
         "the app.</b> Customers could not log in or verify themselves, the app would not open or crashed, or it would "
         "not install or update. Complaints about fees, branches or speed were much less common."),
    text("Question and method", HEADING),
    text("Which problems lead customers to leave 1 or 2 stars, and which bank should act first? The data holds the "
         "newest 500 reviews for each of five anonymised banks. Reviews with 1 or 2 stars were treated as complaints, "
         "and keyword rules gave each complaint one issue category."),
    text("Findings", HEADING),
    text(f"<b>1. Access problems lead.</b> Login and verification had {issues[ACCESS[0]]} complaints, crashes or "
         f"failure to open had {issues[ACCESS[1]]}, and install, update or device problems had {issues[ACCESS[2]]}. "
         f"The next largest named issue, payments, cards and accounts, had {issues['Payments, cards & accounts']}."),
    text(f"<b>2. Bank D is clearly behind.</b> {banks.loc['Bank D', 'rate']:.1%} of its reviews were low-star, against "
         f"{others.min():.1%} to {others.max():.1%} for the others. It received {banks.loc['Bank D', 'access']} access "
         "complaints, about twice as many as the next bank."),
    KeepTogether([bank_table, Spacer(1, 9)]),
    text(f"<b>3. Many complaints are too vague to act on.</b> The rules found no specific issue in {vague} of "
         f"{len(low)} ({vague / len(low):.0%}). Most of these were short comments such as \"bad app\", but the check "
         "described under Limitations showed that some did name a problem the rules missed."),
    text("Recommendations", HEADING),
    text("<b>Trace failed logins first.</b> Compare login and verification failures by phone model and app version. "
         "Check whether locked-out customers can recover without visiting a branch."),
    text("<b>Test updates on older and less common phones.</b> Track crashes and failed installs after each release, "
         "and compare the low-star rate before and after a fix."),
    text("<b>Ask one follow-up question on vague low ratings.</b> A reply such as \"What were you trying to do?\" "
         "would turn some of these vague complaints into useful ones."),
    PageBreak(),
    text("Dashboard", HEADING),
    Image(str(PROJECT / "images" / "dashboard.png"), width=487, height=487 * 10.2 / 14),
    text("Limitations", HEADING),
    text("<b>Reviews are not a survey.</b> They show what some app users chose to write, so the rates do not describe "
         "all customers of a bank."),
    text("<b>The banks cover different dates.</b> Bank D's 500 reviews go back to 25 September and Bank A's only to "
         "27 November. From 28 November to 15 December, when all five banks have reviews, Bank D still had the highest "
         f"low-star rate ({shared_rate['Bank D']:.0%}) and Bank A the lowest ({shared_rate['Bank A']:.0%}), though "
         f"Bank D had only {shared_d} reviews in that period."),
    text(f"<b>Issue categories are approximate.</b> In a check of {len(check)} complaints not used to write the rules, "
         f"the rules matched a separate, AI-assisted reading {matches} times. For the wider question of whether a "
         f"complaint was about app access, they matched {access_matches} times, and the overall share was similar "
         f"({read_access.mean():.0%} by reading, {rule_access.mean():.0%} by rules)."),
    text("<b>Reviews show symptoms, not causes.</b> Internal login, crash and support records would be needed to "
         "confirm why these problems happen."),
    text("Source: github.com/ImTshepi98/sa-banking-sentiment, raw review file, version of 18 December 2026.", NOTE),
]

if __name__ == "__main__":
    SimpleDocTemplate(str(PROJECT / "report" / "project_report.pdf"), pagesize=A4, leftMargin=54, rightMargin=54,
                      topMargin=46, bottomMargin=42,
                      title="What drives low ratings for South African banking apps").build(story)
    print("Saved report/project_report.pdf")
