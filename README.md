# South African Banking Apps: Customer Feedback Analysis

What makes South African banking customers leave 1- and 2-star app reviews, and what should banks fix first?

**Main finding:** about half of all complaints (283 of 554, 51%) are about getting into the app: logging in, opening it, or installing and updating it.

!\[Dashboard](images/dashboard.png)

## Business question

Which problems drive low ratings, which bank is most affected, and where should its team look first?

## Key results

|KPI|Result|
|-|-:|
|Reviews analysed|2,500 (500 per bank)|
|Average rating|4.00 / 5|
|Low-star reviews (1-2 stars)|554 (22.2%)|
|Complaints about getting into the app|283 (51%)|
|Highest low-star rate|Bank D, 34.0%|
|Lowest low-star rate|Bank A, 16.4%|

* **Access problems lead.** Login and verification (107), app won't open or crashes (100) and install, update and device problems (76) are the three largest named issues.
* **Bank D is clearly behind.** It has 111 access complaints, about twice as many as the next bank.

## Recommendations

1. **Trace failed logins first.** Compare login and verification failures by phone model and app version.
2. **Test updates on older and less common phones.** Track crashes and failed installs after each release.
3. **Ask one follow-up question on vague low ratings.** The rules found no specific issue in 131 complaints, mostly short comments such as "bad app".

The full write-up is in the [two-page report](report/project_report.pdf).

## Project files

```text
data/
  customer\_feedback.csv            One row per review
  label\_check.csv                  100 complaints used to test the issue categories
excel/
  customer\_feedback\_analysis.xlsx  Data table, KPI formulas and dashboard
images/
  dashboard.png                    Dashboard image
report/
  project\_report.pdf               Two-page report
src/
  1\_prepare\_data.py                Downloads the reviews and labels complaints
  2\_make\_dashboard.py              Draws the dashboard
  3\_build\_workbook.py              Builds the Excel workbook
  4\_build\_report.py                Builds the PDF report
```

## Tools

* **Excel workbook:** Excel Table, KPI formulas (`COUNTIFS`, `AVERAGEIF`, `MINIFS`), conditional formatting and charts
* **Python:** pandas, openpyxl and reportlab

## Dataset

Public Google Play reviews from South Africa, 25 September to 16 December 2026, collected and anonymised by
[ImTshepi98/sa-banking-sentiment](https://github.com/ImTshepi98/sa-banking-sentiment).
That project does not state a licence, so the review text is not copied here. The first script downloads it from the source when it runs.

|Column|Meaning|
|-|-|
|`Review\_ID`|Anonymised review ID from the source|
|`Review\_Date`|Date the review was posted|
|`Bank`|Anonymised bank, A to E|
|`Star\_Rating`|1 to 5 stars|
|`Rating\_Group`|Low (1-2), Middle (3) or High (4-5)|
|`Issue\_Category`|Main issue in a low-star review; other reviews say "Not a complaint"|
|`Helpful\_Votes`|Number of people who marked the review as helpful|
|`Word\_Count`|Number of words in the review|

## KPI definitions

* **Low-star rate** = reviews with 1 or 2 stars / all reviews.
* **App access complaints** = low-star reviews labelled *Login \& verification*, *App won't open or crashes*, or *Install, update \& device*.
* **Issue category** = the first keyword rule that matches a low-star review. Each review gets one category.

## Limitations

* Reviews show what some app users chose to write, not the views of all customers.
* Each bank's 500 reviews cover different dates, so counts per month should not be compared.
* The keyword rules matched a separate. Small categories are the least certain.
* Reviews show symptoms, not causes. Internal login and crash records would be needed to confirm why problems happen.

