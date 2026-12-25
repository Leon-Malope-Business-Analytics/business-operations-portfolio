# Measurement plan

How management can test whether each proposed change works. Baselines come from the 95,082 delivered orders analysed. **Targets are deliberately not set here.** They should be agreed with the business, and the workbook's `Improvement_Plan` sheet has yellow cells for them.

## Measures per change

| Change | Primary KPI | Baseline | Supporting measures | New data needed |
|---|---|---|---|---|
| Seller deadline alert + scorecard | Seller missed-deadline rate | 9.1% | Missed rate of flagged sellers; avg seller handling (2.85 days) | Alert sent / opened timestamps |
| Carrier route monitoring | Avg carrier transit days | 9.36 | Late rate by route; 90th-percentile transit (19.0 days) | Carrier ID; collection and last-mile scans |
| Proactive delay message | Avg review of late orders | 2.27 | 1–2 star share of late orders (62%); complaints | Message sent timestamp; new promised date |
| Peak capacity plan | Late rate in peak months | 19.0% (Mar 2018) | Transit in peak vs normal months | Carrier capacity agreed vs used |
| Route-based estimates | Late delivery rate | 6.8% | Estimate error (promised minus actual days); conversion rate | Estimate version shown to the customer |
| Boleto reminder | Avg boleto approval hours | 32.2 | Share of boleto orders never paid | Reminder sent timestamp |

## Pilot design

1. **Baseline period:** 4–6 weeks of current data with the new fields added.
2. **Pilot and comparison groups:** apply a change to one group (for example 50 sellers, or two routes) and leave a similar group unchanged. Match groups on volume, region and category.
3. **Duration:** at least 8 weeks, avoiding known peaks unless peak performance is what's being tested.
4. **Analysis:** compare the change in KPI for the pilot group with the change for the comparison group over the same weeks. Report medians as well as averages, and the number of orders behind each figure.
5. **Decision:** keep, adjust or drop each change based on the evidence. Roll out in stages.

## Guardrails

- **Side effects:** faster dispatch should not raise packing errors or returns; tighter estimates should not raise the late rate.
- **Seasonality:** compare peak with peak and normal with normal.
- **One change at a time per group**, or record start dates so effects can be told apart.
- **Customer impact:** track review scores for all orders, not only late ones.

## Monthly KPI review

Refresh `Orders_Data` in the workbook with the latest month. The `Analysis` and `Dashboard` sheets recalculate automatically, so they can be used in a monthly operations review against these baselines.
