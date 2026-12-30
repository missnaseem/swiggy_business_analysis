# Analytical Methodology

## 1. Methodological Overview

This project follows a structured data analytics methodology to transform raw food delivery records into meaningful business insights.

The methodology emphasizes data integrity, reproducibility, modular development, statistical interpretation and business relevance.

The project uses descriptive and exploratory analytics rather than predictive modelling.

## 2. Analytical Workflow

Raw Dataset → Data Loading → Data Profiling → Data Cleaning → Feature Engineering → KPI Calculation → Exploratory Analysis → Business Analysis → Visualization → Validation → Recommendations

## 3. Project Environment

| Component | Technology |
|---|---|
| Programming Language | Python |
| Development Environment | Visual Studio Code |
| Environment Management | Python Virtual Environment |
| Data Processing | Pandas |
| Numerical Operations | NumPy |
| Visualization | Matplotlib |
| Statistical Visualization | Seaborn |
| Path Management | Pathlib |
| Dynamic Module Importing | Importlib |
| Version Control | Git and GitHub |

## 4. Data Loading

The original CSV dataset was loaded into a Pandas DataFrame.

Initial checks included:

- Dataset dimensions.
- Column names.
- Data types.
- Record availability.
- Initial data inspection.

The original dataset was preserved separately from the processed dataset.

## 5. Data Profiling

Exploratory profiling was conducted to understand dataset structure and quality.

The following techniques were applied:

- Missing-value detection.
- Duplicate detection.
- Unique-value analysis.
- Descriptive statistical analysis.
- Numerical validity checks.
- Categorical value inspection.
- Statistical outlier detection.

## 6. Data Cleaning

Data cleaning operations included:

- Removal of unnecessary whitespace.
- Conversion of order dates into datetime format.
- Creation of combined order timestamps.
- Validation of numerical ranges.
- Identification of potential discount anomalies.
- Creation of statistical outlier flags.

All 15,000 original records were retained.

## 7. Statistical Outlier Detection

The Interquartile Range method was used for numerical outlier detection.

IQR = Q3 − Q1

Lower Bound = Q1 − 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Observations outside these boundaries were flagged rather than removed.

This approach preserves potentially meaningful business observations, including expensive orders, long-distance deliveries and low customer ratings.

## 8. Feature Engineering

Feature engineering was performed to support temporal, behavioural and operational analysis.

| Feature Group | Engineered Attributes |
|---|---|
| Temporal | Year, Month, Month_Number, Quarter, Day, Day_Number, Hour |
| Time Classification | Day_Type, Time_Period |
| Delivery Performance | Delivery_Category |
| Customer Satisfaction | Rating_Category |
| Promotional Analysis | Discount_Status, Discount_Percentage |
| Customer Behaviour | Customer_Order_Count, Customer_Type |
| Data Quality | Anomaly and outlier flags |
| Timestamp | Order_DateTime |

The processed dataset contains 38 columns, compared with 15 original columns.

## 9. KPI Calculation

Twenty-five business KPIs were calculated using aggregation, filtering, counting and percentage calculations.

KPI categories include:

- Order performance.
- Customer behaviour.
- Geographical coverage.
- Delivery efficiency.
- Customer satisfaction.
- Promotional activity.
- Order fulfilment.

## 10. Univariate Analysis

Univariate analysis examines individual variables independently.

Techniques used:

- Frequency distribution.
- Percentage distribution.
- Mean and median calculations.
- Descriptive statistics.
- Histogram and density visualization.
- Bar chart visualization.

The analysis identifies dominant categories, popular restaurants, payment preferences and individual numerical distributions.

## 11. Bivariate Analysis

Bivariate analysis examines relationships between two variables.

Techniques used:

- Pearson correlation.
- Scatter plots.
- Linear regression visualization.
- Group-based aggregation.
- Comparative bar charts.
- Correlation matrices.

Pearson correlation coefficients range from −1 to +1.

| Absolute Correlation | General Interpretation |
|---|---|
| 0.00–0.19 | Very weak |
| 0.20–0.39 | Weak to moderate |
| 0.40–0.59 | Moderate |
| 0.60–0.79 | Strong |
| 0.80–1.00 | Very strong |

These ranges are interpretive guidelines rather than universal statistical standards.

Correlation measures linear association and does not establish causation.

## 12. Multivariate and Comparative Analysis

Multiple dimensions were combined to evaluate comparative business performance.

Techniques used:

- Pandas groupby operations.
- Pivot tables.
- Cross-tabulation.
- Multidimensional aggregation.
- Group-based ranking.
- Heatmap visualization.
- Stacked bar charts.

Restaurants and food categories were ranked by recorded order volume. Equal counts were resolved alphabetically.

## 13. Temporal Analysis

Temporal analysis was performed using engineered date and time features.

Techniques used:

- Monthly order aggregation.
- Day-of-week analysis.
- Hourly demand analysis.
- Weekday and weekend comparison.
- Time-period food preference analysis.
- Seven-day moving average.
- Temporal heatmaps.

Weekday and weekend demand was normalized using the number of observed days.

Monthly totals were not normalized for differences in calendar month length.

The moving average was calculated using a seven-day rolling window.

## 14. Customer Segmentation

Customers were classified using recorded order frequency.

| Segment | Rule |
|---|---|
| Single-Order Customer | Exactly one recorded order |
| Repeat Customer | More than one recorded order |

Customer-level aggregation was used to evaluate order frequency, recorded spending and order value contribution.

This is frequency-based segmentation rather than a complete RFM or customer lifetime value model.

## 15. Discount Analysis

Orders were classified into discounted and non-discounted groups.

The analysis compared:

- Order volume.
- Average order value.
- Total order value.
- Average recorded discount.

The analysis is observational and does not measure incremental sales or causal promotional effectiveness.

## 16. Delivery Efficiency Analysis

Delivered orders were classified into four duration-based categories.

| Category | Duration |
|---|---|
| Fast | Up to 30 |
| Moderate | Greater than 30 and up to 45 |
| Slow | Greater than 45 and up to 60 |
| Very Slow | Greater than 60 |

Distance-based categories were also created to examine delivery duration, fees and customer ratings.

These thresholds were selected for analytical purposes and are not verified company service standards.

## 17. Order Fulfilment Analysis

City-level order status counts were calculated using cross-tabulation.

The following performance indicators were evaluated:

- Delivery success rate.
- Cancellation rate.
- Return rate.

Each rate uses total recorded orders within the corresponding city as its denominator.

## 18. Visualization Methodology

The project uses visualizations selected according to analytical purpose.

| Visualization | Application |
|---|---|
| Histogram | Numerical distribution |
| Bar Chart | Category comparison |
| Scatter Plot | Variable relationships |
| Regression Plot | Linear association |
| Heatmap | Correlation and multidimensional comparison |
| Line Chart | Temporal trends |
| Stacked Bar Chart | Composition and fulfilment comparison |

Charts were exported as PNG files at 300 DPI.

A consistent orange-based visual identity was used throughout most analytical modules.

## 19. Modular Python Architecture

| Module | Responsibility |
|---|---|
| Data Loading Module | Load the raw dataset |
| m02_data_profiling.py | Dataset profiling and quality assessment |
| m03_data_cleaning.py | Cleaning and validation flags |
| m04_feature_engineering.py | Analytical feature creation |
| m05_kpi_calculation.py | Business KPI calculations |
| m06_univariate_analysis.py | Individual variable analysis |
| m07_bivariate_analysis.py | Variable relationship analysis |
| m08_multivariate_analysis.py | Comparative analysis |
| m09_temporal_analysis.py | Time-based demand analysis |
| m10_customer_analysis.py | Customer segmentation and discounts |
| m11_delivery_analysis.py | Delivery efficiency and fulfilment |
| config/settings.py | Centralized path configuration |
| main.py | Sequential pipeline execution and validation |

## 20. Automated Output Generation

The pipeline automatically generates:

- Processed CSV dataset.
- KPI summary report.
- Analytical CSV reports.
- PNG visualizations.
- Terminal execution summaries.
- Dataset validation results.

Output directories are organized according to analytical objectives.

## 21. Final Validation

Assertion-based validation was implemented to verify:

- Expected record count.
- Expected feature count.
- Unique order identifiers.
- Absence of missing values.
- Valid order statuses.
- Valid customer rating ranges.
- Expected discount anomaly count.
- Processed dataset availability.

All implemented validation checks passed.

## 22. Methodological Conclusion

The project implements a reproducible analytical workflow that integrates data preparation, statistical exploration, business analysis and automated reporting.

The methodology supports transparent interpretation of observed patterns while acknowledging the limitations of observational data.