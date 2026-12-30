# Key Performance Indicator Definitions

## 1. Purpose

This document defines the business KPIs calculated in the Swiggy Food Delivery Data Analysis project, including their calculation methodology, observed values and business relevance.

## 2. Order and Market Performance KPIs

| KPI | Calculated Value | Formula | Business Purpose |
|---|---:|---|---|---|
| Total Orders | 15,000 | Count of Order_ID | Measure overall order volume |
| Total Customers | 12,981 | Distinct count of Customer_ID | Measure customer base |
| Total Cities | 10 | Distinct count of City | Measure geographical coverage |
| Total Restaurants | 40 | Distinct count of Restaurant_Name | Measure restaurant coverage |
| Total Food Categories | 10 | Distinct count of Food_Category | Measure category diversity |
| Total Order Value | 9,178,830.26 | Sum of Order_Value | Measure recorded transaction value |
| Average Order Value | 611.92 | Total Order Value / Total Orders | Measure average customer spending |
| Median Order Value | 558.46 | Median of Order_Value | Identify typical order value |
| Delivered Order Value | 8,628,691.75 | Sum of Order_Value for delivered orders | Measure successfully delivered order value |

## 3. Delivery and Customer Satisfaction KPIs

| KPI | Calculated Value | Formula | Business Purpose |
|---|---:|---|---|
| Average Delivery Time | 43.21 | Mean Delivery_Time for delivered orders | Evaluate delivery efficiency |
| Average Customer Rating | 3.99 | Mean Rating for delivered orders | Evaluate customer satisfaction |
| Average Delivery Distance | 5.28 km | Mean Distance_km for delivered orders | Evaluate delivery coverage |

## 4. Discount and Delivery Fee KPIs

| KPI | Calculated Value | Formula | Business Purpose |
|---|---:|---|---|
| Total Recorded Discount | 424,358.12 | Sum of Discount | Measure recorded promotional discounts |
| Average Discount | 28.29 | Total Recorded Discount / Total Orders | Measure average discount across all orders |
| Average Delivery Fee | 41.28 | Mean Delivery_Fee | Evaluate average recorded delivery charges |
| Discounted Order Rate | 35.17% | Orders with Discount > 0 / Total Orders × 100 | Measure promotional coverage |

## 5. Order Fulfilment KPIs

| KPI | Calculated Value | Formula | Business Purpose |
|---|---:|---|---|
| Delivered Orders | 14,083 | Count of delivered orders | Measure successful fulfilment |
| Cancelled Orders | 697 | Count of cancelled orders | Measure order cancellations |
| Returned Orders | 220 | Count of returned orders | Measure order returns |
| Delivery Success Rate | 93.89% | Delivered Orders / Total Orders × 100 | Evaluate fulfilment performance |
| Cancellation Rate | 4.65% | Cancelled Orders / Total Orders × 100 | Monitor cancellation frequency |
| Return Rate | 1.47% | Returned Orders / Total Orders × 100 | Monitor return frequency |

## 6. Customer Behaviour KPIs

| KPI | Calculated Value | Formula | Business Purpose |
|---|---:|---|---|
| Repeat Customers | 1,851 | Count of customers with more than one recorded order | Measure repeat purchasing |
| Repeat Customer Rate | 14.26% | Repeat Customers / Total Customers × 100 | Evaluate repeat customer participation |
| Orders per Customer | 1.16 | Total Orders / Total Customers | Measure average purchasing frequency |

## 7. Supporting Analytical Metrics

These metrics were calculated during additional business analysis and are separate from the 25 primary KPIs.

| Metric | Value |
|---|---:|
| Single-Order Customers | 11,130 |
| Single-Order Customer Rate | 85.74% |
| Repeat Customer Order Value | 2,347,532.64 |
| Repeat Customer Order Value Contribution | 25.58% |
| Average Repeat Customer Value | 1,268.25 |
| Average Single-Order Customer Value | 613.77 |
| Discounted Orders | 5,275 |
| Non-Discounted Orders | 9,725 |
| Discounted Order AOV | 614.26 |
| Non-Discounted Order AOV | 610.66 |
| Average Discount Among Discounted Orders | 80.45 |
| Slow and Very Slow Delivered Orders | 5,556 |
| Slow and Very Slow Delivery Share | 39.45% |

## 8. KPI Interpretation Guidelines

- Total order value represents recorded transaction value rather than verified company revenue.
- Average order value includes all recorded order statuses.
- Delivered order value includes successfully delivered orders only.
- Delivery time, distance and customer satisfaction KPIs are calculated using delivered orders.
- Customer frequency is measured within the observed dataset period.
- Discount amounts are not equivalent to verified promotional expenditure.
- Financial profitability cannot be calculated from the available attributes.
- Currency and delivery duration units have not been independently confirmed.
- Percentages are rounded to two decimal places and may not sum to exactly 100%.

## 9. Implementation Details

Python Module: `m05_kpi_calculation.py`

Output File: `03_Outputs/reports/kpi_summary.csv`

Total Primary KPIs: 25

Calculation Status: Successfully Completed

All KPIs were calculated programmatically using the cleaned and enriched dataset.