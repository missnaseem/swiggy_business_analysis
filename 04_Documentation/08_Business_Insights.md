# Business Insights and Analytical Findings

## 1. Executive Summary

The analysis covers 15,000 food delivery orders recorded between January and December 2025.

The dataset contains 12,981 unique customers, 40 restaurants, 10 cities and 10 food categories.

Key findings indicate relatively consistent geographical demand, concentrated evening ordering activity, limited recorded repeat purchasing and meaningful relationships between delivery distance, delivery duration and customer satisfaction.

## 2. Overall Business Performance

| KPI | Result |
|---|---:|
| Total Orders | 15,000 |
| Total Customers | 12,981 |
| Total Order Value | 9,178,830.26 |
| Average Order Value | 611.92 |
| Median Order Value | 558.46 |
| Average Customer Rating | 3.99 |
| Average Delivery Duration | 43.21 |
| Delivery Success Rate | 93.89% |

## 3. Objective 1 – Univariate Analysis Insights

### Order Value Distribution

- Average order value is 611.92.
- Median order value is 558.46.
- The mean exceeds the median, suggesting a right-skewed order value distribution.
- Recorded order values range from 109.48 to 2,280.42.

### Food Category Performance

| Category | Total Orders | Order Share |
|---|---:|---:|
| North Indian | 2,402 | 16.01% |
| Biryani | 1,986 | 13.24% |
| South Indian | 1,799 | 11.99% |
| Chinese | 1,788 | 11.92% |
| Pizza | 1,496 | 9.97% |
| Burgers | 1,319 | 8.79% |
| Desserts | 1,210 | 8.07% |
| Street Food | 1,176 | 7.84% |
| Healthy | 943 | 6.29% |
| Continental | 881 | 5.87% |

North Indian is the leading recorded food category, while Continental has the lowest recorded order volume.

### Restaurant Performance

| Restaurant | Total Orders |
|---|---:|
| Punjabi Tadka | 634 |
| The Curry House | 600 |
| Delhi Darbar | 591 |
| Shahi Rasoi | 577 |
| Dum Biryani | 511 |

Punjabi Tadka records the highest overall restaurant order volume.

### Geographical Demand

- Hyderabad records the highest order volume with 1,574 orders.
- Chennai records the lowest order volume with 1,462 orders.
- Demand is relatively balanced across the ten cities.

### Payment Preferences

| Payment Method | Orders | Share |
|---|---:|---:|
| UPI | 6,276 | 41.84% |
| Credit Card | 3,306 | 22.04% |
| Debit Card | 2,453 | 16.35% |
| Cash | 1,807 | 12.05% |
| Wallet | 1,158 | 7.72% |

Digital payment methods account for approximately 87.95% of recorded orders.

### Customer Satisfaction

| Rating Category | Delivered Orders |
|---|---:|
| Poor | 1 |
| Fair | 414 |
| Good | 7,317 |
| Excellent | 6,351 |

Approximately 97.05% of delivered orders fall within the Good or Excellent rating categories.

## 4. Objective 2 – Bivariate Analysis Insights

### Correlation Findings

| Variable Relationship | Pearson Correlation |
|---|---:|
| Order Value and Delivery Time | −0.0003 |
| Delivery Time and Rating | −0.3892 |
| Distance and Delivery Time | 0.8358 |
| Distance and Delivery Fee | 0.9294 |
| Delivery Time and Delivery Fee | 0.7759 |
| Distance and Rating | −0.3298 |
| Discount and Order Value | 0.0050 |

### Interpretation

- Order value has virtually no linear relationship with delivery duration.
- Longer delivery durations are associated with lower customer ratings.
- Delivery distance has a strong positive association with delivery duration.
- Delivery distance has a very strong positive association with delivery fees.
- Recorded discount amounts show virtually no linear association with order value.

### City-Level Spending

Chennai records the highest average order value of 618.70, while Mumbai records the lowest average order value of 598.79.

### Food Category Ratings

Burgers record the highest average rating of 3.997, while Continental records the lowest average rating of 3.972.

The difference is small and does not establish a meaningful statistical performance gap without further testing.

## 5. Objective 3 – Multivariate Analysis Insights

### Regional Food Preferences

North Indian is the leading food category in nine cities.

Delhi is the exception, where Biryani leads with 213 recorded orders.

### City and Category Spending

- Chinese food in Chennai records the highest city-category average order value of 672.98.
- Burgers in Bengaluru record the lowest city-category average order value of 546.06.

### City-Level Delivery Performance

| City | Average Delivery Duration |
|---|---:|
| Lucknow | 43.77 |
| Chennai | 43.59 |
| Hyderabad | 43.41 |
| Bengaluru | 43.32 |
| Kolkata | 43.24 |
| Pune | 43.21 |
| Ahmedabad | 43.12 |
| Delhi | 42.97 |
| Mumbai | 42.74 |
| Jaipur | 42.71 |

The difference between the highest and lowest city-level averages is only 1.06 delivery-duration units.

### Customer Satisfaction

- Jaipur records the highest reported city-level average rating of 4.01.
- Pizza in Lucknow records the lowest city-category average rating of 3.840.
- Desserts in Kolkata record the highest city-category average rating of 4.077.

### Leading Restaurants

Punjabi Tadka and Shahi Rasoi each lead in three cities by recorded order volume.

## 6. Objective 4 – Temporal Analysis Insights

### Monthly Performance

| Month | Total Orders |
|---|---:|
| January | 1,297 |
| February | 1,152 |
| March | 1,290 |
| April | 1,265 |
| May | 1,258 |
| June | 1,245 |
| July | 1,227 |
| August | 1,265 |
| September | 1,223 |
| October | 1,264 |
| November | 1,254 |
| December | 1,260 |

- January records the highest order volume.
- March records the highest total order value of 806,465.32.
- August records the highest average order value of 636.69.
- February records the lowest total order volume, although its shorter calendar duration must be considered.

### Day-Level Demand

- Tuesday records the highest average daily demand of 42.44 orders.
- Friday records the lowest average daily demand of 40 orders.
- Weekday demand averages 41.20 orders per day.
- Weekend demand averages 40.83 orders per day.

The difference between weekday and weekend average demand is relatively small.

### Peak-Hour Demand

| Hour | Total Orders |
|---|---:|
| 6 PM | 1,438 |
| 7 PM | 1,690 |
| 8 PM | 1,886 |
| 9 PM | 1,693 |
| 10 PM | 1,456 |

The five consecutive hours account for 8,163 orders, representing 54.42% of total recorded demand.

### Food Preferences by Time Period

North Indian is the leading food category across Morning, Afternoon, Evening and Night periods.

No orders were recorded in the defined Late Night period.

### Daily Demand

September 30, 2025, records the highest single-day order volume of 63 orders.

## 7. Customer Segmentation Insights

| Metric | Repeat Customers | Single-Order Customers |
|---|---:|---:|
| Customers | 1,851 | 11,130 |
| Customer Share | 14.26% | 85.74% |
| Total Orders | 3,870 | 11,130 |
| Total Order Value | 2,347,532.64 | 6,831,297.62 |
| Order Value Contribution | 25.58% | 74.42% |
| Average Customer Value | 1,268.25 | 613.77 |

Repeat customers contribute a disproportionately higher share of recorded order value relative to their representation in the customer base.

However, single-order customers cannot automatically be classified as churned customers.

## 8. Discount Performance Insights

| Metric | Discounted | Non-Discounted |
|---|---:|---:|
| Total Orders | 5,275 | 9,725 |
| Average Order Value | 614.26 | 610.66 |
| Total Order Value | 3,240,201.70 | 5,938,628.56 |
| Average Discount | 80.45 | 0.00 |

Discounted orders have an average order value approximately 0.59% higher than non-discounted orders.

This small observational difference supports further promotional investigation but does not establish causal effectiveness or profitability.

## 9. Delivery Efficiency Insights

| Delivery Category | Orders | Average Duration | Average Rating | Share |
|---|---:|---:|---:|---:|
| Fast | 2,925 | 24.11 | 4.21 | 20.77% |
| Moderate | 5,602 | 38.09 | 4.05 | 39.78% |
| Slow | 3,680 | 51.97 | 3.88 | 26.13% |
| Very Slow | 1,876 | 71.10 | 3.65 | 13.32% |

Customer ratings consistently decline across slower delivery categories.

Slow and very slow deliveries collectively represent 39.45% of delivered orders.

## 10. Distance-Based Delivery Insights

| Distance | Average Duration | Average Fee | Average Rating |
|---|---:|---:|---:|
| 0–3 km | 29.99 | 28.64 | 4.15 |
| 3–6 km | 39.62 | 37.69 | 4.03 |
| 6–10 km | 53.30 | 50.83 | 3.86 |
| Above 10 km | 73.32 | 70.68 | 3.61 |

Orders beyond 10 km have approximately 2.44 times the average delivery duration of orders within 3 km.

Longer delivery distances are associated with higher fees and lower customer ratings.

## 11. Order Fulfilment Insights

| City | Delivery Success Rate | Cancellation Rate | Return Rate |
|---|---:|---:|---:|
| Ahmedabad | 93.97% | 4.97% | 1.06% |
| Bengaluru | 93.41% | 5.23% | 1.36% |
| Chennai | 94.12% | 4.58% | 1.30% |
| Delhi | 93.10% | 5.01% | 1.89% |
| Hyderabad | 94.16% | 4.00% | 1.84% |
| Jaipur | 94.40% | 4.32% | 1.28% |
| Kolkata | 94.79% | 4.33% | 0.88% |
| Lucknow | 93.68% | 4.67% | 1.64% |
| Mumbai | 93.00% | 4.95% | 2.05% |
| Pune | 94.25% | 4.43% | 1.32% |

Kolkata demonstrates the highest observed delivery success rate.

Mumbai and Bengaluru present potential areas for targeted fulfilment investigation.

## 12. Overall Business Conclusion

The most actionable observed patterns involve delivery efficiency, evening demand concentration, customer repeat purchasing and city-specific fulfilment performance.

These findings provide a foundation for operational investigation, controlled experimentation and evidence-based business planning.

All conclusions remain subject to the scope and limitations of the supplied dataset.