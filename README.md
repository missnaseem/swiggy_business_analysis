# Swiggy Food Delivery Data Analysis Using Python

**NAME** - SABOORA NASEEM | **TOOL USED** - PYTHON , PANDAS , NUMPY , MATPLOTLIB , SEABORN

### End-to-End Business Analytics | Exploratory Data Analysis | Customer Intelligence | Operational Performance

## Project Overview

This project presents an end-to-end Python-based business analytics solution for analysing food delivery transactions.

It investigates customer purchasing behaviour, geographical demand, food preferences, delivery efficiency, customer satisfaction, promotional activity and temporal ordering patterns.

The project implements a modular analytical pipeline that transforms raw transaction records into structured business insights, automated reports and visualizations.


## Project Highlights

| Metric | Result |
|---|---:|
| Records Analysed | 15,000 |
| Unique Customers | 12,981 |
| Cities Covered | 10 |
| Restaurants | 40 |
| Food Categories | 10 |
| Original Features | 15 |
| Processed Features | 38 |
| Business KPIs | 25 |
| Analytical Visualizations | 32 |
| CSV Reports | 32 |
| Core Objectives Completed | 4 |
| Additional Objectives Completed | 4 |
| Dataset Validation | Passed |

## Business Problem

Food delivery platforms must balance customer satisfaction, delivery efficiency, demand fluctuations, customer engagement and promotional effectiveness.

This project examines these business challenges through structured data analysis to identify potential operational improvements and strategic opportunities.

## Project Objectives

### Core Objectives

1. Univariate analysis.
2. Bivariate relationship analysis.
3. Multivariate and comparative performance analysis.
4. Temporal and demand trend analysis.

### Additional Objectives

5. Customer segmentation and purchasing behaviour.
6. Discount performance analysis.
7. Delivery efficiency and distance analysis.
8. City-wise order fulfilment analysis.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pathlib
- Importlib
- Visual Studio Code
- Git and GitHub

## Dataset Overview

The dataset contains 15,000 food delivery records covering January–December 2025.

Original attributes include:

- Order and customer identifiers.
- City and restaurant information.
- Food category.
- Order date and time.
- Order value.
- Delivery duration and distance.
- Customer rating.
- Payment method.
- Order status.
- Discount and delivery fee.

## Project Architecture

    Project Root/
    |
    |-- 01_DATASET/
    |   |-- Raw Dataset/
    |   |-- Processed dataset/
    |
    |-- 02_src/
    |   |-- Data loading module
    |   |-- m02_data_profiling.py
    |   |-- m03_data_cleaning.py
    |   |-- m04_feature_engineering.py
    |   |-- m05_kpi_calculation.py
    |   |-- m06_univariate_analysis.py
    |   |-- m07_bivariate_analysis.py
    |   |-- m08_multivariate_analysis.py
    |   |-- m09_temporal_analysis.py
    |   |-- m10_customer_analysis.py
    |   |-- m11_delivery_analysis.py
    |
    |-- 03_Outputs/
    |   |-- Charts/
    |   |-- reports/
    |   |-- Insights/
    |
    |-- 04_Documentation/
    |   |-- 01_Project_Overview.md
    |   |-- 02_Data_Dictionary.md
    |   |-- 03_Project_Objectives.md
    |   |-- 04_KPI_Definitions.md
    |   |-- 05_Analysis_Methodology.md
    |   |-- 06_Business_Recommendations.md
    |   |-- 07_Data_Quality_Report.md
    |   |-- 08_Business_Insights.md
    |   |-- 09_Project_Limitations.md
    |   |-- 10_Validation_Report.md
    |
    |-- config/
    |   |-- settings.py
    |
    |-- main.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Analytical Workflow

Raw Dataset → Data Profiling → Data Cleaning → Feature Engineering → KPI Calculation → Exploratory Analysis → Business Analysis → Visualization → Validation → Business Recommendations

## Data Quality and Preparation

The dataset was evaluated for:

- Missing values.
- Duplicate records.
- Invalid numerical values.
- Statistical outliers.
- Potential business anomalies.

No missing values or duplicate order identifiers were identified.

One potential discount anomaly was flagged and retained.

Statistical outliers were detected using the Interquartile Range method and preserved to maintain analytical transparency.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Recorded Order Value | 9,178,830.26 |
| Average Order Value | 611.92 |
| Median Order Value | 558.46 |
| Delivered Order Value | 8,628,691.75 |
| Average Delivery Duration | 43.21 |
| Average Customer Rating | 3.99 |
| Delivery Success Rate | 93.89% |
| Cancellation Rate | 4.65% |
| Return Rate | 1.47% |
| Repeat Customer Rate | 14.26% |
| Discounted Order Rate | 35.17% |

## Key Business Insights

### Customer Behaviour

- 85.74% of customers placed only one recorded order.
- Repeat customers contribute 25.58% of total recorded order value.

### Food Category Performance

- North Indian is the leading food category in nine out of ten cities.
- Delhi records Biryani as its leading food category.

### Delivery Performance

- Distance and delivery duration have a Pearson correlation of 0.8358.
- Delivery duration and customer ratings have a correlation of −0.3892.
- Slow and very slow deliveries account for 39.45% of delivered orders.

### Temporal Demand

- The busiest recorded ordering hour is 8 PM.
- Orders between 6 PM and 11 PM account for 54.42% of recorded demand.

### Promotional Analysis

- Discounted orders record an average order value only 0.59% higher than non-discounted orders.
- Further controlled experimentation is required to evaluate promotional effectiveness.

### Order Fulfilment

- Kolkata records the highest delivery success rate of 94.79%.
- Bengaluru records the highest cancellation rate of 5.23%.
- Mumbai records the highest return rate of 2.05%.

## Visualization Highlights

### Food Category Demand

![Food Category Demand](03_Outputs/Charts/01_Univariate/02_food_category.png)

### Delivery Duration and Customer Rating

![Delivery Time vs Rating](03_Outputs/Charts/02_Bivariate/02_Delivery_Time_vs_Rating.png)

### Numerical Correlation Analysis

![Correlation Heatmap](03_Outputs/Charts/02_Bivariate/06_correlation_heatmap.png)

### City and Food Category Spending

![City Category Order Value](03_Outputs/Charts/03_Multivariate/01_city_category_order_value.png)

### Hourly Order Demand

![Hourly Demand](03_Outputs/Charts/04_Temporal/04_hourly_demand.png)

### Customer Segmentation

![Customer Segmentation](03_Outputs/Charts/05_Customer/01_customer_segmentation.png)

### Distance-Based Delivery Performance

![Distance Delivery Performance](03_Outputs/Charts/06_Delivery/02_distance_delivery_time.png)

## Business Recommendations

- Test targeted second-order incentives.
- Investigate delivery route and restaurant allocation improvements.
- Strengthen operational preparedness during evening demand peaks.
- Conduct controlled promotional experiments.
- Investigate city-specific cancellation and return patterns.
- Develop regional food category strategies.
- Implement automated data quality monitoring.

## Installation and Execution

### Prerequisites

- Python
- Git
- Visual Studio Code or another Python development environment

### Clone the Repository

    git clone [https://github.com/missnaseem/swiggy_business_analysis]

Navigate to the cloned project directory.

### Create a Virtual Environment

    python -m venv .venv

### Activate the Virtual Environment on Windows

    .venv\Scripts\activate

### Install Dependencies

    python -m pip install -r requirements.txt

### Execute the Analytical Pipeline

    python main.py

The required raw dataset must be available in the configured raw dataset directory before execution.

## Automated Outputs

The pipeline generates:

- Cleaned and enriched dataset.
- Business KPI summary.
- 32 analytical visualizations.
- 32 analytical CSV reports.
- Terminal execution summaries.
- Dataset validation results.

## Project Validation

    All dataset validation checks passed!
    Total Records: 15000
    Total Features: 38
    Charts Generated: 32
    Reports Generated: 32

    PROJECT EXECUTION SUCCESSFUL

Observed final execution duration: 24.336 seconds.

## Documentation

| Document | Description |
|---|---|
| [Project Overview](04_Documentation/01_Project_Overview.md) | Business problem and project scope |
| [Data Dictionary](04_Documentation/02_Data_Dictionary.md) | Definitions of all processed features |
| [Project Objectives](04_Documentation/03_Project_Objectives.md) | Core and additional analytical objectives |
| [KPI Definitions](04_Documentation/04_KPI_Definitions.md) | KPI formulas and business interpretation |
| [Analysis Methodology](04_Documentation/05_Analysis_Methodology.md) | Analytical techniques and workflow |
| [Business Recommendations](04_Documentation/06_Business_Recommendations.md) | Strategic action plan |
| [Data Quality Report](04_Documentation/07_Data_Quality_Report.md) | Data profiling and quality assessment |
| [Business Insights](04_Documentation/08_Business_Insights.md) | Detailed analytical findings |
| [Project Limitations](04_Documentation/09_Project_Limitations.md) | Assumptions and constraints |
| [Validation Report](04_Documentation/10_Validation_Report.md) | Final execution and validation results |

## Future Enhancements

- Interactive business intelligence dashboard.
- Demand forecasting.
- Advanced customer segmentation.
- Customer churn analysis.
- Promotional effectiveness modelling.
- Automated unit and integration testing.
- Geospatial delivery analysis.

## Disclaimer

This project is an independent educational analysis based on the dataset.

It is not an official Swiggy business report.

Recorded order values should not be interpreted as verified company revenue or profitability. Currency and delivery duration units have not been independently confirmed.

Statistical associations do not establish causation.

## Author

**Saboora Naseem**

B.Sc. Computer Science Student

Business Analytics | Data Analytics | Python | SQL | Excel | Power BI

GitHub: [missnaseem](https://github.com/missnaseem)

## Project Status

Analytical Pipeline: Completed

Core and Additional Objectives: Completed

Dataset Validation: Passed

Project Documentation: Prepared
