# Inventory and Demand Analysis

An Excel analysis of why a five-store retailer sells out of some products while others pile up, with a reorder model tested on 90 days of data.

**Main result:** reorder points based on each item's supplier lead time cut sold-out days from **11.5% to 1.6%** in the test, with 8% more stock and 2% more orders.

## The business problem

The retailer runs out of popular products and holds excess stock of slow-moving ones. The project answers four questions:

1. Which products sell fastest and slowest?
2. Which items sell out, and why?
3. When should each store reorder each product, and how much?
4. Would that have worked better than what the retailer did?

## Findings

* **Stockouts cost an estimated 6.0% of customer need.** Items were sold out on 11.4% of days, about 430,905 lost units.
* **Popularity is not the cause.** The best-selling products were sold out on 10.3% of days, the slowest on 13.4%. The best seller sells only 37% more than the weakest.
* **Lead time is the pattern.** Items that arrive in one day were sold out on 23.2% of days. Items that take four days were sold out on 4.0%.
* **Stock is in the wrong place.** One-day items hold 1.6 days of cover and account for half of all lost units. Four-day items hold 5.4 days.

## Test results

Reorder levels were set with earlier data, then tested on the last 90 days (2 November 2023 to 30 January 2024).

|Measure|Retailer|Reorder model|Change|
|-|-:|-:|-:|
|Sold-out days|11.5%|1.6%|−86%|
|Lost units|50,673|5,499|−89%|
|Average stock per item|298|323|+8%|
|Orders placed|3,398|3,458|+2%|

## Recommendations

1. Fix the 29 one-day items first. They cause half of the lost units.
2. Pause orders for the 14 items above their maximum level. Ten of them have a four-day lead time.
3. Order the 64 items at or below their reorder point: 18,373 units at closing on 30 January 2024.
4. Recalculate reorder points monthly, and at once when demand shifts. Customer need was 38% lower on epidemic days.

## Files

|File|Contents|
|-|-|
|[Inventory\_Demand\_Analysis.xlsx](Inventory_Demand_Analysis.xlsx)|Analysis, reorder model, test and interactive dashboard|
|[data/sales\_data.csv](data/sales_data.csv)|Source data: 76,000 rows, 16 columns|
|[data/data\_dictionary.md](data/data_dictionary.md)|Meaning of every column and measure|
|[dashboard/dashboard.png](dashboard/dashboard.png)|Picture of the dashboard|
|[report/](report/)|Short report as PDF and Word|

To use the workbook, download it and open it in Excel. Choose a store in the yellow cell on **Dashboard**, or change the yellow inputs on **Assumptions**. Recalculation can take up to a minute.

## Method

|Step|Main Excel functions|
|-|-|
|Check the data and reconcile totals|COUNT, COUNTIF, SUMPRODUCT|
|Measure lead time by matching each order to the day its units arrive|SUMPRODUCT, MATCH|
|Analyse months, products and items|SUMIFS, AVERAGEIFS, RANK, EDATE|
|Test what explains sold-out days|AVERAGEIF, CORREL|
|Set reorder points|STDEV, NORMSINV, SQRT, ROUNDUP|
|Simulate 90 days of ordering|MIN, IF, CHOOSE|
|Build the dashboard|INDEX, MATCH, LARGE, data validation, charts|

**Reorder point** = average daily need × lead time + safety stock

**Safety stock** = Z-score × standard deviation of daily need × √lead time

**Maximum level** = reorder point + average daily need × order cycle

The model uses a 95% service level and a 2-day order cycle. Both are planning choices. Results for other settings are on the Backtest sheet.

Lead time is not a column in the dataset. It was worked out from the stock movements, and one fixed lead time per item explains the arrival of every order tested.

## Limits

* The data is synthetic, so the figures do not describe a real retailer.
* Lost units rely on the dataset's demand estimate. It is used only on sold-out days, because on many other days it is above sales even though stock was left.
* The test assumes suppliers deliver in full and on time.
* Product costs, storage limits and minimum order sizes are not in the data.
* The best of three simple monthly forecasts was still wrong by 14% on average.

## Data source

[Retail Store Inventory and Demand Forecasting](https://www.kaggle.com/datasets/atomicd/retail-store-inventory-and-demand-forecasting) by `atomicd` on Kaggle. See the Kaggle page for the licence.

