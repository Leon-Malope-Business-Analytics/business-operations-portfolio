# Operations reporting and SLA tracker

An Excel workbook that shows which support tickets are overdue, who owns them and where service targets are being missed. It uses 2,330 tickets from 2023.

## The problem

Managers could not see which work was late, who was responsible for it or which service level agreement (SLA) targets were being missed.

## Key findings

Position at 31 December 2023:

|Measure|Result|
|-|-|
|Tickets finished|1,908 of 2,330 (81.9%)|
|Resolution deadlines met|66.4% (target 85%)|
|First response deadlines met|87.3%|
|Overdue tickets|420, of which 70 are high priority|

1. **Tickets that go very late are never finished.** No ticket was completed more than 5 days after its deadline. 416 of the 420 overdue tickets are already past that point.
2. **Performance fell through the year.** Deadlines met dropped from 76% in January to 61% in December, while ticket volumes did not grow.
3. **Priority makes no difference.** High-priority tickets take 32.5 hours on average and low-priority tickets 32.3, because both get the same deadline.
4. **Phone is the weakest channel.** It met 76.0% of first response deadlines, against 91.7% for email.

## Recommendations

1. Review the 235 tickets that are more than 180 days late, then close, reassign or escalate each one.
2. Escalate any ticket to a team lead when it is two days late.
3. Set shorter deadlines for high-priority tickets.
4. Review phone cover at busy times.

Read the [two-page report](reports/SLA_Performance_Report.pdf) for the full reasoning.

## What is in this repository

|Folder|Contents|
|-|-|
|[excel](excel)|`Operations\_SLA\_Tracker.xlsx`, the full workbook|
|[data](data)|The source CSV and a description of its columns|
|[dashboard](dashboard)|Dashboard and weekly report images, and a dashboard PDF|
|[reports](reports)|Performance report (Word and PDF) and a weekly report (PDF)|
|[docs](docs)|Explanation of the main formulas|

## The workbook

|Sheet|Purpose|
|-|-|
|Dashboard|Headline figures, six charts and the most urgent tickets|
|Weekly\_Report|One page with key figures, risks and actions|
|Overdue\_List|The 25 most urgent overdue tickets, ranked by priority, then days overdue|
|Performance|Results by team, topic, owner, priority and channel, with monthly and weekly trends|
|Tracker|Every ticket with its owner, deadline, status, overdue flag and SLA result|
|Settings|Report date, SLA target and lists|
|Data\_Checks|16 checks on the data and totals|
|Raw\_Data|The source data, unchanged|

To use it, download the workbook, open it in Excel and change the report date in `Settings`. Every sheet recalculates to show the position on that day.

## Method

* **Overdue:** not finished, and past its deadline at the end of the report date.
* **Completion rate:** finished tickets / all tickets.
* **SLA met:** deadlines met / (deadlines met + missed). An open ticket past its deadline counts as missed.

Data issues found and handled:

* 68 tickets used a second spelling of one topic. I merged the two.
* 15 SLA flags in the source disagreed with the recorded times, so I recalculated every SLA result.
* 2 first responses were recorded before the ticket was created. I left them in, as they do not change the result.

## Limits

* The dataset gives no SLA target. The 85% target, action owners and due dates are my assumptions.
* Some old tickets may have been solved but never closed. The data cannot show this.
* Deadlines run in calendar hours, including weekends.

## Skills shown

Excel (`COUNTIFS`, `SUMIFS`, `INDEX`/`MATCH`, `SUMPRODUCT`, dates, named ranges, conditional formatting, charts), data checking, KPI reporting and written recommendations.

## Data source

[Technical Support Dataset](https://www.kaggle.com/datasets/suvroo/technical-support-dataset) by suvroo on Kaggle. The dataset stays under the licence shown on its Kaggle page.

