# South African Banking Apps: Customer Feedback Analysis

What makes South African banking customers leave 1- and 2-star app reviews, and what should banks fix first?

**Main finding:** about half of all complaints (283 of 554, 51%) are about getting into the app: logging in, opening it, or installing and updating it.

![Dashboard](images/dashboard.png)

## Business question

Which problems drive low ratings, which bank is most affected, and where should its team look first?

## Key results

| KPI | Result |
|---|---:|
| Reviews analysed | 2,500 (500 per bank) |
| Average rating | 4.00 / 5 |
| Low-star reviews (1-2 stars) | 554 (22.2%) |
| Complaints about getting into the app | 283 (51%) |
| Highest low-star rate | Bank D, 34.0% |
| Lowest low-star rate | Bank A, 16.4% |

- **Access problems lead.** Login and verification (107), app won't open or crashes (100) and install, update and device problems (76) are the three largest named issues.
- **Bank D is clearly behind.** It has 111 access complaints, about twice as many as the next bank.

## Recommendations

1. **Trace failed logins first.** Compare login and verification failures by phone model and app version.
2. **Test updates on older and less common phones.** Track crashes and failed installs after each release.
3. **Ask one follow-up question on vague low ratings.** The rules found no specific issue in 131 complaints, mostly short comments such as "bad app".

The full write-up is in the [two-page report](report/project_report.pdf).

## Project files

```text
data/
  customer_feedback.csv            One row per review
  label_check.csv                  100 complaints used to test the issue categories
excel/
  customer_feedback_analysis.xlsx  Data table, KPI formulas and dashboard
images/
  dashboard.png                    Dashboard image
report/
  project_report.pdf               Two-page report
src/
  1_prepare_data.py                Downloads the reviews and labels complaints
  2_make_dashboard.py              Draws the dashboard
  3_build_workbook.py              Builds the Excel workbook
  4_build_report.py                Builds the PDF report
```

## Tools

- **Excel workbook:** Excel Table, KPI formulas (`COUNTIFS`, `AVERAGEIF`, `MINIFS`), conditional formatting and charts
- **Python:** pandas, matplotlib, openpyxl and reportlab

AI assistance (Claude) was used to write the scripts, first draft and label check.

## Dataset

Public Google Play reviews from South Africa, 25 September to 16 December 2026, collected and anonymised by
[ImTshepi98/sa-banking-sentiment](https://github.com/ImTshepi98/sa-banking-sentiment).
That project does not state a licence, so the review text is not copied here. The first script downloads it from the source when it runs.

| Column | Meaning |
|---|---|
| `Review_ID` | Anonymised review ID from the source |
| `Review_Date` | Date the review was posted |
| `Bank` | Anonymised bank, A to E |
| `Star_Rating` | 1 to 5 stars |
| `Rating_Group` | Low (1-2), Middle (3) or High (4-5) |
| `Issue_Category` | Main issue in a low-star review; other reviews say "Not a complaint" |
| `Helpful_Votes` | Number of people who marked the review as helpful |
| `Word_Count` | Number of words in the review |

## KPI definitions

- **Low-star rate** = reviews with 1 or 2 stars / all reviews.
- **App access complaints** = low-star reviews labelled *Login & verification*, *App won't open or crashes*, or *Install, update & device*.
- **Issue category** = the first keyword rule that matches a low-star review. Each review gets one category.

## Run it yourself

```bash
pip install -r requirements.txt
python src/1_prepare_data.py
python src/2_make_dashboard.py
python src/3_build_workbook.py
python src/4_build_report.py
```

Step 3 replaces the workbook, including any changes made in Excel.

## Limitations

- Reviews show what some app users chose to write, not the views of all customers.
- Each bank's 500 reviews cover different dates, so counts per month should not be compared.
- The keyword rules matched a separate, AI-assisted reading for 75 of 100 test complaints. Small categories are the least certain.
- Reviews show symptoms, not causes. Internal login and crash records would be needed to confirm why problems happen.
