# Data dictionary

## Original columns

| Column | Meaning |
|---|---|
| `PO_ID` | Purchase order number; unique |
| `Supplier` | Supplier name; underscores were replaced with spaces in the cleaned file |
| `Order_Date` | Date the order was placed |
| `Delivery_Date` | Date of delivery; blank in 87 rows |
| `Item_Category` | Electronics, MRO (maintenance, repair and operations), Office Supplies, Packaging or Raw Materials |
| `Order_Status` | Delivered, Partially Delivered, Pending or Cancelled |
| `Quantity` | Units ordered |
| `Unit_Price` | List price per unit before negotiation |
| `Negotiated_Price` | Price per unit after negotiation |
| `Defective_Units` | Units found defective; blank in 136 rows |
| `Compliance` | Whether the order followed procurement policy (Yes or No) |

## Columns added in the cleaned CSV

| Column | Calculation |
|---|---|
| `Lead_Time_Days` | Delivery date − order date; blank if the date is missing or earlier than the order date |
| `List_Value` | Quantity × unit price |
| `Negotiated_Value` | Quantity × negotiated price |
| `Savings` | List value − negotiated value |
| `Quality_Flag` | Data issues found in the row, or `OK` |

## Extra columns in the workbook's `Clean_Data` sheet

| Column | Meaning |
|---|---|
| `Order_Month` | First day of the order month |
| `In_Scope` | 1 if the order counts towards spend, based on the `Assumptions` sheet |
| `Received` | 1 if the order counts as received, based on the `Assumptions` sheet |
| `Defect_Checked` | 1 if the order was received and has a defect count |
| `Defective_Value` | Defective units × negotiated price, for checked orders |
