# Data dictionary

One row = one product in one store on one day.

## Source columns

| Column | Meaning | Used |
| --- | --- | --- |
| Date | Day of the record | Yes |
| Store ID | S001 to S005 | Yes |
| Product ID | P0001 to P0020 | Yes |
| Category | Product category. The same product appears under several, so it is not used. | No |
| Region | Region of the store | No |
| Inventory Level | Units in stock at opening | Yes |
| Units Sold | Units sold that day | Yes |
| Units Ordered | Units ordered from the supplier that day | Yes |
| Price | Selling price | Yes |
| Discount | Discount | No |
| Weather Condition | Weather that day | No |
| Promotion | 1 = promotion, 0 = none | Yes |
| Competitor Pricing | Competitor's price | No |
| Seasonality | Season | No |
| Epidemic | 1 = epidemic day, 0 = not | Yes |
| Demand | Estimated demand that day | On sold-out days only |

Inventory Level is read as opening stock because opening stock − units sold + units received equals the next day's level on every row.

## Calculated columns (workbook, Data sheet Q to T)

| Column | Formula |
| --- | --- |
| Sold Out | 1 when units sold equal the inventory level |
| Lost Units | On sold-out days, demand − units sold, never below zero |
| Customer Need | Units sold + lost units |
| Received Next Morning | Next day's inventory level − (inventory level − units sold) |
