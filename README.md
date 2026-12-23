# Order Fulfilment Process Improvement: Olist E-Commerce

> Where does an online marketplace lose time between "order placed" and "order delivered", and what should it fix first?
> A business process improvement case study built on \*\*95,082 real orders\*\* from Brazil's Olist marketplace.



## The business problem

Olist connects small sellers to Brazil's largest online marketplaces and ships through logistics partners. Each order shows the customer an estimated delivery date. When that promise is broken, customers leave poor public reviews, which damages future sales.

**Questions answered**

1. How long does each stage of the order-to-delivery process take?
2. Which stage drives late deliveries?
3. Does lateness affect customer reviews, and by how much?
4. Where are delays concentrated: which sellers, regions and months?
5. What should change, and how would management know it worked?

## Key findings

|#|Finding|Evidence|
|-|-|-|
|1|**Carrier transit is the bottleneck**|Transit is **74%** of the 12.6-day average lead time. Late orders spend **27.9 days** in transit vs **8.0** for on-time orders (3.5×).|
|2|**Missed seller deadlines are an early warning**|9.1% of orders reached the carrier after the seller's shipping limit. They were late **20.9%** of the time vs **5.4%** (3.8×). The top 10% of sellers cause **77%** of missed deadlines.|
|3|**Lateness costs reviews**|Late orders average **2.27 stars** vs **4.29**. Just 1–3 days late already drops the score to 3.29; **62%** of late orders get 1–2 stars.|
|4|**Peaks break the carrier network**|Late rate hit **12.4%** in Nov 2017 (Black Friday) and **19.0%** in Mar 2018, when transit stretched to 13 days while seller handling stayed near 3.|
|5|**Distance and destination matter**|Interstate orders: 8.1% late vs 4.6% within a state. Rio de Janeiro (12,210 orders, 12.2% late) and North-East states (up to 21%) run well above average.|

**Ruled out:** product category (all large categories sit between 5.1% and 8.2% late) and payment approval (under half a day on average) are not main drivers.

> These are associations in historical data, not proof of cause. The recommendations below are designed to be tested.

|Where the time goes|Seller deadlines|
|-|-|
|!\[Stage breakdown](images/chart\_stage\_breakdown.png)|!\[Seller deadline](images/chart\_seller\_deadline.png)|
|**Reviews**|**Monthly trend**|
|!\[Reviews](images/chart\_reviews\_by\_lateness.png)|!\[Monthly](images/chart\_monthly\_late\_rate.png)|

## Process maps

**Current process (AS-IS)**, reconstructed from the order timestamps. The orange notes show the evidence for each friction point.

!\[AS-IS process](images/process\_as\_is.png)

**Proposed process (TO-BE).** Blue boxes are new or changed steps, and each one has a KPI to track in a pilot.

!\[TO-BE process](images/process\_to\_be.png)

## Recommendations

|Priority|Action|Owner (example)|KPI|Baseline|
|-|-|-|-|-|
|High|Seller deadline alert 24 h before the shipping limit + monthly scorecard; review sellers above 3× the average missed rate|Seller Ops|Missed-deadline rate|9.1%|
|High|Weekly carrier transit tracking by route; reallocate or renegotiate the slowest routes (RJ, North-East)|Logistics|Avg transit days|9.4|
|High|Proactive delay message with a new date when transit runs over|Customer Service|Avg review, late orders|2.27|
|Medium|Peak-season capacity plan agreed with carriers six weeks ahead|Logistics|Peak-month late rate|19.0%|
|Medium|Route-based delivery estimates from historical transit times|Data / Product|Late delivery rate|6.8%|
|Low|Automatic boleto (bank slip) payment reminder after 12 hours|Payments|Boleto approval hours|32|



### The Excel workbook

All **95,082 orders** are in the workbook, and every number is a live formula (about 950,000 of them, with no errors).

|Sheet|What it shows|
|-|-|
|`Start\_Here`|Business problem, definitions, how to use the workbook|
|`Dashboard`|KPI tiles and five charts linked to the analysis|
|`Orders\_Data`|Excel Table of all orders; stage durations and flags are formulas, e.g. `=E2-D2` for transit, `=IF(INT(E2)>F2,"Late","On time")`|
|`Analysis`|KPIs and breakdowns built with `COUNTIFS`, `AVERAGEIFS`, `MEDIAN`: stages, seller deadlines, reviews, months, states, routes, payment, categories|
|`Seller\_Scorecard`|The 25 sellers with the most missed dispatch deadlines, with conditional formatting for review candidates|
|`Process\_Maps`|AS-IS and TO-BE steps with the data evidence for each (live-linked text)|
|`Improvement\_Plan`|Actions, owners, KPIs, baselines linked to `Analysis`, target cells to agree, status drop-downs|
|`Data\_Dictionary`|Every column and the data-cleaning log|



## Method

1. **Collect:** downloaded the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle (9 CSV tables, 99,441 orders).
2. **Clean:** joined orders, items, payments, reviews, customers, sellers and product categories into one row per order. Kept delivered orders with all five timestamps present and in a valid sequence (95,082).
3. **Measure:** calculated payment approval, seller handling, carrier transit and total lead time; flagged late deliveries and missed seller deadlines.
4. **Diagnose:** compared late and on-time orders by stage, seller, route, state, month, category, payment type and review score.
5. **Redesign:** mapped the current process from the timestamps, marked friction points with evidence, and designed a TO-BE process.
6. **Plan:** turned the findings into prioritised actions, each with an owner, a KPI, a baseline and a pilot design.
7. **Check:** rebuilt every metric with Excel formulas and confirmed it matched the Python results.

**Definitions**

* **Late:** delivered to the customer after the estimated delivery date shown at purchase.
* **Missed seller deadline:** handed to the carrier after the item's `shipping\_limit\_date`.
* **Lead time:** purchase timestamp to customer delivery timestamp, in days.

## Limitations

* Timestamps show when each stage *ended*, not *why* it took long. Findings are associations.
* The data covers 2016–2018. Carriers, payment methods (such as instant payments) and the seller mix have changed since.
* Carrier identity isn't in the data, so performance by carrier can't be measured yet.
* 1,373 delivered orders with out-of-sequence timestamps were excluded.

## Data source and licence

* **Data:** Olist, *Brazilian E-Commerce Public Dataset by Olist*, [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The processed data and the data-based outputs in this repository (workbook, charts, report, deck, dashboard) are shared under the same licence.
* This is an independent portfolio project, not affiliated with or endorsed by Olist.

## Author

**Leon Malope**, 
leonmoagimalope@gmail.com

