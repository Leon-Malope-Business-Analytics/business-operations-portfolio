"""Step 1: download the public reviews, label each complaint, save data/customer_feedback.csv.

Run from the project folder:  python src/1_prepare_data.py

The review text is used only to work out the issue category. It is NOT saved,
because it belongs to the reviewers and can name people and banks.
"""
import re
from pathlib import Path

import pandas as pd

# Pinned to one version of the source so results can be reproduced.
SOURCE_URL = (
    "https://raw.githubusercontent.com/ImTshepi98/sa-banking-sentiment/"
    "7a3dafe806d5bbaf77e8aaff0845dfbe411baebe/data/raw/sa_banks_reviews_raw.csv"
)
PROJECT = Path(__file__).resolve().parents[1]

# Rules are checked from top to bottom. The FIRST match wins, so each review
# gets one category. Specific topics come before broad ones.
ISSUE_RULES = [
    ("Lotto, ads & notifications",
     r"\blott?o\b|lottery|powerball|spin the wheel|\bads?\b|advert|pop.?ups?\b|spam|notifications?\b.*(stop|useless|annoy)|gambl"),
    ("Login & verification",
     r"log(ging|ged)?.?\s?(me )?(in|on|out)\b|\blogins?\b|sign(ing)? in|password|\bpin\b|selfi|selfy|\bface\b|facial|\bfoto\b|"
     r"photo|camera|biometric|fingerprint|verif|\botp\b|authenti|block(s|ed|ing)?\b|access (to )?(my|your|the|ones?|one's) (bank )?(account|app|profile)"),
    ("Install, update & device",
     r"updat|upgrad|instal|download|compatib|compitab|storage|huawei|play ?store|app store|new version|my (new )?(phone|device|tablet)\b.*(support|work)"),
    ("Fees & data costs",
     r"\bfees?\b|charg(e|es|ed|ing)\b|expensive|(buy|need|use|have|without|out|using) (mobile )?data\b|airtime"),
    ("App won't open or crashes",
     r"crash|(not|n't|nt|cant|cannot|refus\w*|struggl\w*|trouble|unable|fail\w*|problem\w*|never|wont|dont|forever|won t)\b.{0,25}\b(open|launch|load|start)|"
     r"not opening|open(s|ing)? (and|then) clos|clos(es|ing) (itself|on)|keeps? (on )?clos|freez|frozen|glitch|\bbugs?\b|buggy|error|maintenance|offline|"
     r"(not|n't|nt|dont|never|stopped|stop) (even )?work|not responding|went wrong|something wrong|unavailable|\bdown\b|try again|technical|initiali"),
    ("Payments, cards & accounts",
     r"statement|transfer|payment|pay\b|payshap|\bcards?\b|beneficiar|debit order|debits?\b|balance|transact|money|funds|withdraw|refund|"
     r"deposit|loan|credit|open(ing)? (an|a|my|the)?\s?(\w+ )?account|electricity|limit|savings|fraud|scam|steal|stole"),
    ("Branch & customer support",
     r"branch|call cent|customer (service|care|support)|consultant|poor service|bad service|\bservices?\b|no help|assist|support|respon[ds]"),
    ("Speed & ease of use",
     r"\bslow|\blag|user.?friendly|difficult|confus|complicat|too many steps|dark (mode|theme)|font|takes? (too |so )?(long|forever)|hard to|navigat"),
]
OTHER = "No specific issue given"


def label_issue(text):
    text = str(text).lower().replace("\u2019", "'")
    for name, pattern in ISSUE_RULES:
        if re.search(pattern, text, flags=re.S):
            return name
    return OTHER


def rating_group(stars):
    return "Low (1-2)" if stars <= 2 else "Middle (3)" if stars == 3 else "High (4-5)"


def build(raw):
    raw = raw.drop_duplicates("review_id").copy()
    raw["review_date"] = pd.to_datetime(raw["review_date"])
    out = pd.DataFrame({
        "Review_ID": raw["review_id"],
        "Review_Date": raw["review_date"].dt.date,
        "Bank": raw["bank_label"],
        "Star_Rating": raw["score"],
        "Rating_Group": raw["score"].map(rating_group),
        "Issue_Category": "Not a complaint",
        "Helpful_Votes": raw["thumbs_up"],
        "Word_Count": raw["content"].astype(str).str.split().str.len(),
    })
    low = out["Star_Rating"] <= 2
    out.loc[low, "Issue_Category"] = raw.loc[low, "content"].map(label_issue)
    return out.sort_values(["Review_Date", "Review_ID"]).reset_index(drop=True)


if __name__ == "__main__":
    data = build(pd.read_csv(SOURCE_URL))
    data.to_csv(PROJECT / "data" / "customer_feedback.csv", index=False)
    print(f"Saved {len(data):,} reviews, {(data.Star_Rating <= 2).sum()} complaints")
