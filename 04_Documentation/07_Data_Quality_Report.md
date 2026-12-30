# Data Quality Assessment Report

## 1. Purpose

The purpose of this report is to evaluate the completeness, consistency, uniqueness and validity of the Swiggy food delivery dataset before performing business analysis.

Data profiling, validation checks, anomaly detection and statistical outlier detection were conducted to ensure analytical reliability and transparency.

## 2. Initial Dataset Assessment

| Quality Parameter | Result |
|---|---:|
| Total Records | 15,000 |
| Original Columns | 15 |
| Numerical Columns | 6 |
| Non-Numerical Columns | 9 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Duplicate Order IDs | 0 |
| Unique Order IDs | 15,000 |
| Unique Customer IDs | 12,981 |

## 3. Data Completeness Assessment

All 15 original columns were examined for missing and null values.

| Metric | Result |
|---|---:|
| Total Original Data Cells | 225,000 |
| Missing Cells | 0 |
| Non-Missing Cells | 225,000 |
| Data Completeness | 100% |

### Assessment

No missing values were identified. Therefore, missing-value imputation and record removal were not required.

## 4. Data Uniqueness Assessment

| Validation Check | Issues Identified | Status |
|---|---:|---|
| Duplicate Rows | 0 | Passed |
| Duplicate Order IDs | 0 | Passed |
| Missing Order IDs | 0 | Passed |
| Missing Customer IDs | 0 | Passed |

Repeated Customer_ID values were retained because a customer can legitimately place multiple orders.

Order_ID was treated as the primary record identifier.

## 5. Data Validity Assessment

Business validation rules were applied to identify logically invalid numerical values.

| Column | Validation Rule | Invalid Records | Status |
|---|---|---:|---|
| Order_Value | Greater than 0 | 0 | Passed |
| Delivery_Time | Greater than 0 | 0 | Passed |
| Rating | Between 1 and 5 | 0 | Passed |
| Distance_km | Greater than 0 | 0 | Passed |
| Discount | Greater than or equal to 0 | 0 | Passed |
| Delivery_Fee | Greater than or equal to 0 | 0 | Passed |
| Discount | Should not exceed Order_Value under the assumed discount definition | 1 | Flagged |

## 6. Descriptive Statistical Assessment

| Feature | Minimum | Q1 | Median | Mean | Q3 | Maximum | Std. Dev. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Order_Value | 109.48 | 399.57 | 558.46 | 611.92 | 766.83 | 2280.42 | 287.72 |
| Delivery_Time | 12.00 | 32.00 | 41.00 | 43.23 | 52.00 | 90.00 | 15.41 |
| Rating | 1.70 | 3.70 | 4.00 | 3.99 | 4.30 | 5.00 | 0.48 |
| Distance_km | 0.50 | 3.00 | 4.60 | 5.29 | 6.90 | 20.00 | 3.14 |
| Discount | 0.00 | 0.00 | 0.00 | 28.29 | 50.05 | 149.98 | 45.38 |
| Delivery_Fee | 10.00 | 31.83 | 38.98 | 41.28 | 48.57 | 111.35 | 13.53 |

These statistics provide an initial understanding of numerical distributions, variability and potential extreme observations.

## 7. Statistical Outlier Detection

### 7.1 Methodology

The Interquartile Range (IQR) method was applied to all six original numerical features.

- Q1 = 25th percentile
- Q3 = 75th percentile
- IQR = Q3 − Q1
- Lower Bound = Q1 − (1.5 × IQR)
- Upper Bound = Q3 + (1.5 × IQR)

Observations falling outside the calculated boundaries were classified as statistical outliers.

### 7.2 Outlier Detection Results

| Feature | Outlier Count | Outlier Percentage |
|---|---:|---:|
| Order_Value | 392 | 2.61% |
| Delivery_Time | 310 | 2.07% |
| Rating | 173 | 1.15% |
| Distance_km | 452 | 3.01% |
| Discount | 966 | 6.44% |
| Delivery_Fee | 393 | 2.62% |

### 7.3 Outlier Treatment Strategy

All statistical outliers were retained and flagged using dedicated validation columns.

The following considerations supported this decision:

- High-value orders may represent legitimate customer purchases.
- Longer delivery durations may reflect operational challenges.
- Long-distance deliveries may represent valid service requests.
- Low customer ratings provide valuable satisfaction-related insights.
- Large discounts may represent legitimate promotional campaigns.
- High delivery fees may be associated with longer delivery distances.

Removing these observations without sufficient business justification could introduce analytical bias and eliminate valuable operational information.

Outlier counts are feature-specific. A single record may contain multiple outlier flags; therefore, these counts should not be added together to determine the number of unique affected records.

## 8. Business Anomaly Investigation

### 8.1 Identified Anomaly

One record was identified where the recorded discount exceeded the recorded order value.

| Attribute | Recorded Value |
|---|---|
| Order ID | SWG104445 |
| Customer ID | CUST24071 |
| City | Pune |
| Restaurant | Udupi Express |
| Food Category | South Indian |
| Order Date | 2025-12-11 |
| Order Time | 18:22 |
| Order Value | 116.94 |
| Discount | 123.38 |
| Delivery Fee | 29.80 |
| Order Status | Delivered |
| Payment Method | UPI |
| Delivery Time | 18 |
| Rating | 4.00 |
| Distance | 2 km |

### 8.2 Anomaly Calculations

| Metric | Value |
|---|---:|
| Recorded Order Value | 116.94 |
| Recorded Discount | 123.38 |
| Discount Excess | 6.44 |
| Calculated Discount Percentage | 105.51% |
| Affected Records | 1 |
| Percentage of Dataset | Approximately 0.0067% |

### 8.3 Potential Explanations

- Data entry or recording error.
- Incorrect discount calculation.
- Promotional adjustment.
- Differences between gross and net order value definitions.
- Inconsistent transaction recording.

These are possible explanations rather than confirmed causes.

### 8.4 Treatment Decision

The record was retained and marked using Discount_Anomaly_Flag.

No arbitrary correction was applied because the original transaction details and business definitions were unavailable.

The anomaly should be investigated before using the dataset for financial reconciliation or promotional profitability analysis.

## 9. Data Cleaning Operations

| Operation | Treatment Applied |
|---|---|
| Missing Value Assessment | No imputation required |
| Duplicate Assessment | No removal required |
| String Standardization | Leading and trailing whitespace removed |
| Date Conversion | Order_Date converted to datetime format |
| Timestamp Creation | Order_Date and Order_Time combined |
| Numerical Validation | Business validity checks performed |
| Statistical Outliers | Retained and flagged |
| Discount Anomaly | Retained and flagged |
| Record Preservation | All original records retained |

## 10. Before and After Cleaning

| Quality Parameter | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Records | 15,000 | 15,000 |
| Total Columns | 15 | 23 |
| Missing Values | 0 | 0 |
| Duplicate Order IDs | 0 | 0 |
| Records Removed | 0 | 0 |
| Records Retained | 15,000 | 15,000 |
| Record Retention Rate | 100% | 100% |

Eight additional columns were introduced during cleaning and validation.

A further 15 analytical features were subsequently created during feature engineering, resulting in a final dataset containing 38 columns.

## 11. Final Dataset Validation

| Validation Check | Result |
|---|---|
| Expected Record Count | Passed |
| Expected Column Count | Passed |
| Unique Order IDs | Passed |
| Missing Value Check | Passed |
| Order Status Validation | Passed |
| Rating Range Validation | Passed |
| Discount Anomaly Count | Passed |
| Processed Dataset Availability | Passed |

### Final Execution Results

| Metric | Result |
|---|---:|
| Total Records | 15,000 |
| Total Features | 38 |
| Missing Values | 0 |
| Duplicate Order IDs | 0 |
| Charts Generated | 32 |
| CSV Reports Generated | 32 |
| Execution Exit Code | 0 |
| Final Execution Duration | 24.336 seconds |

## 12. Data Governance Recommendations

- Implement automated schema validation for incoming datasets.
- Enforce unique order identifiers.
- Standardize date and time formats.
- Maintain documented definitions for financial attributes.
- Implement automated anomaly detection for discounts.
- Monitor unusual delivery durations and delivery charges.
- Maintain separate raw and processed datasets.
- Document all data transformations.
- Establish periodic data quality monitoring.
- Investigate flagged records using original transaction information.

## 13. Data Quality Limitations

- Dataset authenticity has not been independently verified.
- Financial attribute definitions are not fully documented.
- Currency and delivery duration units remain unconfirmed.
- Statistical outliers are not necessarily data errors.
- The cause of the discount anomaly remains unverified.
- Validation confirms internal consistency against implemented rules, not the real-world accuracy of every transaction.

## 14. Conclusion

The dataset demonstrates strong structural completeness and uniqueness, with no missing values or duplicate order identifiers.

One potential business anomaly and several statistical outliers were identified and transparently flagged without removing original records.

All implemented final dataset validation checks passed successfully.

The processed dataset is suitable for descriptive, exploratory and comparative business analysis, subject to the documented assumptions and limitations.