# Project Objectives – Swiggy Food Delivery Data Analysis

## 1. Primary Business Objective

The primary objective of this project is to analyse food delivery transactions using Python to identify customer purchasing patterns, regional demand, delivery performance, customer satisfaction and operational improvement opportunities.

The project combines descriptive statistics, exploratory data analysis, comparative analysis and business intelligence techniques to support informed decision-making.

## 2. Core Analytical Objectives

### Objective 1 – Univariate Analysis

**Purpose:** Understand individual dataset variables, their distributions and overall business performance.

**Business Questions:**

- What is the typical order value?
- Which food categories receive the highest number of orders?
- Which restaurants generate the highest order volume?
- Which cities contribute the most orders?
- What are the most preferred payment methods?
- How are customer ratings distributed?
- What proportion of orders are delivered, cancelled or returned?

**Analytical Techniques:**

- Descriptive statistics
- Frequency distribution
- Percentage distribution
- Central tendency analysis
- Histogram and bar chart visualization

**Deliverables:**

- 7 analytical charts
- 7 CSV reports

**Python Module:** `m06_univariate_analysis.py`

**Status:** Completed

---

### Objective 2 – Bivariate Analysis

**Purpose:** Examine relationships between two variables to identify associations affecting customer behaviour and operational performance.

**Business Questions:**

- Are higher order values associated with longer delivery durations?
- Which cities record higher average order values?
- How is delivery duration associated with customer satisfaction?
- Which food categories receive higher average ratings?
- How is delivery distance associated with delivery duration?
- What relationships exist among numerical business variables?

**Analytical Techniques:**

- Pearson correlation analysis
- Regression visualization
- Scatter plot analysis
- Group-based aggregation
- Correlation matrix analysis
- Correlation heatmap visualization

**Deliverables:**

- 6 analytical charts
- 4 CSV reports

**Python Module:** `m07_bivariate_analysis.py`

**Status:** Completed

---

### Objective 3 – Multivariate and Comparative Analysis

**Purpose:** Evaluate business performance across multiple dimensions, including cities, restaurants and food categories.

**Business Questions:**

- How does average order value vary across cities and food categories?
- Which cities experience longer average delivery durations?
- How do customer ratings vary across geographical locations and food categories?
- Which food categories dominate demand in each city?
- Which restaurants receive the highest order volume in each city?

**Analytical Techniques:**

- Multidimensional grouping
- Pivot table analysis
- Cross-tabulation
- Comparative performance analysis
- Group-based ranking
- Heatmap visualization
- Stacked bar chart visualization

**Deliverables:**

- 5 analytical charts
- 6 CSV reports

**Python Module:** `m08_multivariate_analysis.py`

**Status:** Completed

---

### Objective 4 – Temporal and Demand Trend Analysis

**Purpose:** Identify time-based purchasing patterns and demand fluctuations to support operational planning.

**Business Questions:**

- Which months record the highest order volume?
- How does total order value change throughout the year?
- Which days of the week experience the highest average demand?
- What are the peak ordering hours?
- How does weekday demand compare with weekend demand?
- Which food categories are preferred during different time periods?
- What daily demand patterns can support operational planning?

**Analytical Techniques:**

- Time-based feature extraction
- Monthly aggregation
- Daily and hourly demand analysis
- Normalized weekday and weekend comparison
- Seven-day moving average
- Temporal heatmap visualization
- Trend analysis

**Deliverables:**

- 8 analytical charts
- 7 CSV reports

**Python Module:** `m09_temporal_analysis.py`

**Status:** Completed

## 3. Additional Business Objectives

The following objectives were introduced to extend the project beyond its core analytical requirements and strengthen its business decision-support capabilities.

### Objective 5 – Customer Segmentation and Purchasing Behaviour

**Purpose:** Understand customer purchasing frequency and identify potential repeat-purchase opportunities.

**Business Questions:**

- What percentage of customers place multiple orders?
- How much recorded order value is contributed by repeat customers?
- What is the distribution of customer order frequency?
- How does average recorded customer value differ between customer segments?

**Analytical Techniques:**

- Customer-level aggregation
- Frequency-based segmentation
- Customer contribution analysis
- Percentage distribution

**Expected Business Value:** Support customer engagement and repeat-purchase strategies.

**Status:** Completed

---

### Objective 6 – Discount Performance Analysis

**Purpose:** Examine recorded promotional discounts and their relationship with customer spending.

**Business Questions:**

- What proportion of orders receive discounts?
- How does average order value differ between discounted and non-discounted orders?
- What is the average recorded discount amount?
- Do the observed spending differences warrant further promotional investigation?

**Analytical Techniques:**

- Discount-based segmentation
- Comparative aggregation
- Average order value analysis

**Expected Business Value:** Support evidence-based promotional evaluation and future controlled experiments.

**Status:** Completed

**Combined Deliverables for Objectives 5 and 6:**

- 3 analytical charts
- 4 CSV reports

**Python Module:** `m10_customer_analysis.py`

---

### Objective 7 – Delivery Efficiency and Distance Analysis

**Purpose:** Assess delivery performance and its relationship with customer satisfaction and delivery distance.

**Business Questions:**

- What proportion of delivered orders fall into each delivery performance category?
- How do customer ratings vary across delivery categories?
- How does delivery distance relate to delivery duration?
- How do delivery charges vary across distance categories?
- Which delivery segments present potential improvement opportunities?

**Analytical Techniques:**

- Delivery duration classification
- Distance-based segmentation
- Comparative performance analysis
- Group-based statistical aggregation

**Expected Business Value:** Support delivery optimization, service quality monitoring and operational efficiency.

**Status:** Completed

---

### Objective 8 – Order Fulfilment Analysis

**Purpose:** Evaluate geographical differences in successful deliveries, cancellations and returns.

**Business Questions:**

- Which cities record the highest delivery success rates?
- Which cities experience higher cancellation rates?
- Which cities experience higher return rates?
- Where should further operational investigation be prioritized?

**Analytical Techniques:**

- Order status aggregation
- Percentage-based performance measurement
- Geographical comparison
- Stacked bar chart visualization

**Expected Business Value:** Support order fulfilment monitoring and targeted operational investigations.

**Status:** Completed

**Combined Deliverables for Objectives 7 and 8:**

- 3 analytical charts
- 3 CSV reports

**Python Module:** `m11_delivery_analysis.py`

## 4. Supporting Technical Objectives

- Develop a modular and reproducible Python analytical pipeline.
- Perform comprehensive data profiling and quality assessment.
- Identify and flag statistical outliers and potential business anomalies.
- Preserve original data integrity.
- Create analytical features to support business analysis.
- Calculate and document 25 business KPIs.
- Automate visualization and analytical report generation.
- Implement dataset validation checks.
- Maintain structured project documentation.

## 5. Objective Completion Summary

| Objective | Analytical Area | Status |
|---|---|---|
| 1 | Univariate Analysis | Completed |
| 2 | Bivariate Analysis | Completed |
| 3 | Multivariate Analysis | Completed |
| 4 | Temporal Analysis | Completed |
| 5 | Customer Segmentation | Completed |
| 6 | Discount Performance | Completed |
| 7 | Delivery Efficiency | Completed |
| 8 | Order Fulfilment | Completed |

## 6. Deliverable Summary

| Analytical Module | Charts | CSV Reports |
|---|---:|---:|
| KPI Calculation | 0 | 1 |
| Univariate Analysis | 7 | 7 |
| Bivariate Analysis | 6 | 4 |
| Multivariate Analysis | 5 | 6 |
| Temporal Analysis | 8 | 7 |
| Customer and Discount Analysis | 3 | 4 |
| Delivery and Fulfilment Analysis | 3 | 3 |
| **Total** | **32** | **32** |

## 7. Project Success Criteria

| Success Criterion | Achievement |
|---|---|
| Completion of Core Objectives | 4 of 4 |
| Completion of Additional Objectives | 4 of 4 |
| Records Successfully Processed | 15,000 |
| Final Dataset Features | 38 |
| Business KPIs | 25 |
| Analytical Charts | 32 |
| Analytical CSV Reports | 32 |
| Dataset Validation | Passed |
| Final Execution Exit Code | 0 |

## 8. Business Scope

The project focuses on descriptive and exploratory analysis rather than predictive modelling or causal inference.

Recommendations are derived from observed dataset patterns and represent potential business opportunities requiring further operational validation.

The analysis does not establish actual company revenue, profitability, customer lifetime value or promotional return on investment.

## 9. Conclusion

All four core analytical objectives and four additional business objectives were successfully implemented.

The completed analytical pipeline provides a structured foundation for understanding customer behaviour, regional demand, delivery operations and service performance through reproducible Python-based analysis.