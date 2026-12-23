# Procurement KPI Analysis

An Excel analysis of 777 purchase orders across five suppliers. It asks whether negotiated savings still look good once product quality and compliance are taken into account.

!\[Procurement KPI dashboard](images/dashboard.png)

## Main findings

1. **Delta Logistics' defects outweigh its savings.** Its defect rate is 14.9%, against 6.8% overall. On received orders with a defect count, it saved 436k, but the defective units were worth 828k. The rate is 14% to 15% in every category, so product mix does not explain it.
2. **Beta Supplies roughly breaks even.** It has the best savings rate (8.4%), but its defective units (564k) are worth slightly more than the savings on the same orders (531k).
3. **Delta Logistics also has the most non-compliant spend.** It accounts for 2.85M of 6.47M, or 44%. Only 61% of its orders are compliant.
4. **Savings alone do not separate the suppliers.** Savings rates range only from 7.7% to 8.4%.
5. **66 pending orders look out of date.** They were placed before 1 July 2023 and are worth 4.73M.

## Recommendations

* Start a corrective action plan with Delta Logistics, and hold new volume until its defect rate improves.
* Review quality with Beta Supplies before accepting its price advantage as a real saving.
* Find out why Delta Logistics, Beta Supplies and Gamma Co orders are marked non-compliant.
* Check each old pending order and close, chase or cancel it.
* Record the promised delivery date, the quantity received and any supplier credits, so on-time delivery and the true cost of defects can be measured.

## Files

|Path|Contents|
|-|-|
|`excel/procurement\_kpi\_analysis.xlsx`|Workbook with a dashboard, supplier scorecard, category analysis, monthly trend, data checks and adjustable assumptions|
|`report/project\_report.pdf`|Two-page summary of the findings|
|`data/raw/procurement\_kpi\_raw.csv`|Original dataset, unchanged|
|`data/cleaned/procurement\_kpi\_cleaned.csv`|Cleaned dataset with calculated columns and quality flags|
|`data/data\_dictionary.md`|Meaning of every column|
|`scripts/analysis.py`|Repeats the cleaning and KPI calculations in Python and draws the dashboard image|

## Excel formulas shown

* `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `INDEX`/`MATCH`, `IFERROR` and `SUMPRODUCT`
* Excel Tables, drop-down lists, conditional formatting and native charts
* An assumptions sheet that drives every KPI
* Data quality checks and reconciliation checks

## KPI definitions

|KPI|Calculation|Orders used|
|-|-|-|
|Negotiated spend|Quantity × negotiated price|All except cancelled|
|Savings %|(List value − negotiated spend) ÷ list value|All except cancelled|
|Compliant orders %|Orders marked "Yes" ÷ orders|All except cancelled|
|Defect rate|Defective units ÷ units ordered|Delivered or partially delivered, with a defect count|
|Value of defective units|Defective units × negotiated price|Same as defect rate|
|Lead time|Delivery date − order date|Delivered or partially delivered, with a valid delivery date|

## Data cleaning

|Issue|Rows|Treatment|
|-|-:|-|
|Missing delivery date|87|Kept, but left out of lead time|
|Missing defect count|136|Kept, but left out of the defect rate; not treated as zero|
|Delivered before it was ordered|1|Kept, with lead time left blank|
|Quantity of exactly 5,000|6|Kept; can be excluded on the `Assumptions` sheet|
|Duplicate PO numbers|0|None found|

Excluding the 5,000-unit orders changes the savings rate by less than 0.1 percentage points and does not change the findings.

## Limitations

* The dataset page describes the data as real and anonymised. Some patterns, such as six consecutive orders of exactly 5,000 units, suggest that at least part of it is simulated. Treat the results as a portfolio exercise.
* The source does not state a currency, so none is shown.
* There is no promised delivery date. The 14-day lead time limit is an assumption, not a measure of on-time delivery.
* There are no item descriptions, so suppliers' prices cannot be compared like for like.
* The value of defective units is an exposure, not a confirmed loss. Refunds and replacements are not recorded.
* Partially delivered orders show the quantity ordered, not the quantity received.

```

## Data source

[Procurement KPI Analysis Dataset](https://www.kaggle.com/datasets/shahriarkabir/procurement-kpi-analysis-dataset) by Shahriar Kabir on Kaggle, licensed CC0 (public domain).

