# Analysis notes

Detailed findings from the 95,082 delivered Olist orders (purchased 15 Sep 2016 – 29 Aug 2018). Each section separates **what the data shows** from **possible explanations**, which would need more evidence. All figures can be traced to the `Analysis` sheet of the workbook or to `data/processed/summary/`.

## 1. Baseline

| Measure | Value |
|---|---|
| Delivered orders | 95,082 |
| Late orders | 6,509 (6.8%) |
| Average / median lead time | 12.6 / 10.3 days |
| Average promised delivery time | 24.4 days |
| Average days late (late orders only) | 10.6 |
| Average review | 4.15 |

**Shows:** customers are promised about twice as long as orders usually take, yet 6.8% still arrive late, by more than 10 days on average.
**Possible explanation:** estimates are padded in general but not by route, so slow routes still miss while fast routes are over-promised.

## 2. Stage durations

| Average days | On time | Late | Late ÷ on time |
|---|---|---|---|
| Payment approval | 0.39 | 0.50 | 1.3× |
| Seller handling | 2.65 | 5.57 | 2.1× |
| Carrier transit | 8.00 | 27.88 | 3.5× |
| Total lead time | 11.05 | 33.95 | 3.1× |

**Shows:** transit is 74% of lead time overall and accounts for most of the extra time in late orders. Seller handling roughly doubles.
**Caution:** the data cannot split transit into collection, line-haul and last-mile, so the exact point of delay inside transit is unknown.

## 3. Seller dispatch deadlines

| Seller dispatch | Orders | Late rate | Avg review |
|---|---|---|---|
| On time | 86,394 | 5.4% | 4.20 |
| Missed deadline | 8,688 | 20.9% | 3.70 |

- 27.9% of all late orders started with a missed seller deadline.
- The top 10% of sellers (295 of 2,949) account for 76.8% of missed deadlines.
- The 25 sellers with the most misses account for 27.7% of all missed deadlines (`Seller_Scorecard` sheet).

**Shows:** a missed deadline is a strong early signal of a late delivery, and the problem is concentrated in a small group of sellers.
**Possible explanations:** seller capacity, stock problems or late carrier collection. Seller-level interviews or extra data would be needed to tell these apart.

## 4. Reviews

| Days late | Orders | Avg review | 1–2 star share |
|---|---|---|---|
| On time | 88,573 | 4.29 | 9% |
| 1–3 | 1,860 | 3.29 | 32% |
| 4–7 | 1,794 | 2.10 | 68% |
| 8–14 | 1,476 | 1.67 | 80% |
| 15+ | 1,379 | 1.72 | 78% |

**Shows:** the review score falls steeply in the first week of lateness and then levels off.
**Implication:** the first few days late matter most, which is when a proactive message could still change the customer's experience.

## 5. Monthly trend

- Volume rose from about 4,500 orders a month to 7,287 in November 2017 (Black Friday) and stayed around 6,000–7,000.
- Late rate: 12.4% (Nov 2017), 14.2% (Feb 2018), 19.0% (Mar 2018), against 3–4% in quieter months.
- In Feb–Mar 2018, average transit rose to about 13 days while seller handling stayed near 3 days.

**Possible explanation:** carrier capacity did not keep up with the step change in volume. Without carrier data this cannot be confirmed; events affecting Brazilian logistics in early 2018 could also play a part.

## 6. Geography

- Interstate orders: 11.9 transit days and 8.1% late. Same-state orders: 4.8 days and 4.6% late.
- Highest late rates: AL 21.1%, MA 17.8%, SE 15.3%, PI 14.1%, CE 14.0%.
- Rio de Janeiro: 12,210 orders, 12.2% late. It is the second-largest source of late orders (1,492) after São Paulo (1,813, from a much larger base).
- Some remote northern states (AM, AP, RR) have long transit but low late rates because their estimates are very generous (40+ days).

**Implication:** route-based estimates and route-level carrier monitoring would target the problem better than one national rule.

## 7. Factors checked and ruled out as main drivers

- **Product category:** categories with 1,000+ orders range from 5.1% to 8.2% late. There is no stand-out category.
- **Payment approval:** averages 9.7 hours overall. Boleto payments take about 32 hours against about 4 for credit cards: a real delay, but a small one compared with transit.
- **Weekday of purchase:** late rates range from 6.3% to 7.5%, with no meaningful pattern.
- **Multi-item orders:** not more likely to be late (7.0% for one item, about 5% for two or more).

## 8. Issues for further investigation

1. Transit sub-stages and carrier identity, to find out where inside transit the time is lost.
2. Root causes for the most frequently late sellers (capacity, stock, collection).
3. How accurate the delivery estimates are by route, and whether tighter promises would raise late rates.
4. Whether early 2018 had external disruptions that explain part of the peak.
