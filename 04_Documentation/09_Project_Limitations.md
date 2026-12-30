# Project Limitations and Analytical Assumptions

## 1. Purpose

This document outlines the limitations, assumptions and methodological constraints associated with the Swiggy Food Delivery Data Analysis project.

Transparent documentation of these limitations supports responsible interpretation of analytical findings.

## 2. Dataset Authenticity

The analysis is based on the supplied internship dataset.

The dataset has not been independently verified against official Swiggy operational records.

Therefore, findings should not be presented as confirmed statements about Swiggy's actual company-wide performance.

## 3. Dataset Coverage

The dataset contains 15,000 orders across ten cities during January–December 2025.

Limitations include:

- Restricted geographical coverage.
- Limited observation period.
- Unknown sampling methodology.
- Unverified representativeness of the broader customer population.
- Absence of historical data for multi-year comparison.

## 4. Financial Attribute Limitations

The dataset does not contain sufficient financial information to calculate:

- Actual company revenue.
- Net profit.
- Gross profit.
- Contribution margin.
- Restaurant commission revenue.
- Delivery operating costs.
- Promotional return on investment.
- Customer acquisition cost.

Order_Value is interpreted as recorded transaction value.

Its gross or net financial definition has not been independently verified.

Currency has not been explicitly confirmed.

## 5. Delivery Performance Limitations

The dataset does not provide:

- Promised delivery time.
- Restaurant preparation time.
- Rider assignment time.
- Dispatch time.
- Traffic conditions.
- Weather conditions.
- Rider availability.
- Delivery route information.

Therefore, delivery delays cannot be attributed to specific operational causes.

The recorded delivery duration unit has not been independently confirmed.

## 6. Customer Behaviour Limitations

Customer segmentation is based on recorded order frequency within the dataset period.

Limitations include:

- Absence of complete customer purchase histories.
- Absence of customer demographic information.
- Unknown customer acquisition dates.
- Unknown customer activity outside the dataset.
- Limited ability to identify actual customer churn.

A customer with one recorded order is classified as a single-order customer, not necessarily a lost customer.

Customer lifetime value cannot be reliably estimated from the available information.

## 7. Discount Analysis Limitations

The analysis compares discounted and non-discounted orders using observational data.

It does not account for:

- Campaign targeting.
- Promotional eligibility.
- Customer purchasing intent.
- Restaurant-funded discounts.
- Platform-funded discounts.
- Campaign costs.
- Control groups.
- Seasonal promotional effects.

Consequently, the analysis cannot establish incremental sales, promotional causality or discount profitability.

## 8. Statistical Limitations

Pearson correlation was used to examine linear relationships.

The following limitations apply:

- Correlation does not establish causation.
- Near-zero correlation does not rule out nonlinear relationships.
- Confounding variables may influence observed associations.
- Statistical significance tests were not performed.
- Confidence intervals were not calculated.
- No multivariable regression model was implemented.

Small differences between city or category averages should not automatically be interpreted as meaningful performance differences.

## 9. Outlier Treatment Limitations

The IQR method identifies statistically unusual observations.

However:

- Statistical outliers are not necessarily invalid records.
- Distribution characteristics influence outlier thresholds.
- A record may contain multiple outlier flags.
- Outlier retention may influence mean-based metrics.

All statistical outliers were retained to avoid unjustified record removal.

## 10. Identified Discount Anomaly

One record contains a discount greater than its recorded order value.

The record was flagged and retained.

Its cause could not be determined without original transaction information and verified financial definitions.

This anomaly may affect discount-related calculations.

## 11. Custom Classification Assumptions

The project uses analyst-defined categories for:

- Delivery duration.
- Customer ratings.
- Delivery distance.
- Time periods.
- Customer order frequency.

These classifications were selected for exploratory analysis and do not represent verified official Swiggy business standards.

## 12. Temporal Analysis Limitations

- Only one calendar year is available.
- Long-term seasonality cannot be established.
- Monthly totals are not adjusted for differences in month length.
- Festival and holiday effects were not separately evaluated.
- External demand drivers are unavailable.
- Zero recorded orders during a time period do not necessarily establish zero actual demand.

The seven-day moving average is a descriptive smoothing technique rather than a forecasting model.

## 13. Order Fulfilment Limitations

The dataset identifies delivered, cancelled and returned orders but does not provide detailed failure reasons.

Therefore, the analysis cannot establish whether fulfilment failures were caused by customers, restaurants, delivery partners or platform-related issues.

## 14. Analytical Scope Limitations

The project does not include:

- Predictive modelling.
- Machine learning.
- Demand forecasting.
- Causal inference.
- Full RFM segmentation.
- Customer lifetime value modelling.
- Geospatial route optimization.
- Real-time operational monitoring.

These areas may be considered for future project development.

## 15. Technical Validation Limitations

The final pipeline passed all implemented assertion-based dataset validation checks.

However:

- The validation rules are specific to the supplied dataset.
- A separate automated unit-testing suite has not been completed.
- Individual chart outputs have not been independently audited in this documentation process.
- File counts confirm output availability, not the correctness of every individual report.
- Execution performance may vary across systems.

## 16. Future Enhancement Opportunities

| Enhancement | Required Information or Capability |
|---|---|
| Customer Churn Analysis | Extended customer purchase histories |
| Demand Forecasting | Multi-year historical order data |
| Promotional ROI | Campaign costs and incremental sales |
| Delivery SLA Monitoring | Promised and actual delivery timestamps |
| Profitability Analysis | Revenue and operating cost information |
| Route Optimization | Geographical coordinates and route data |
| Customer Segmentation | Additional behavioural and demographic attributes |
| Statistical Validation | Hypothesis testing and confidence intervals |
| Production Reliability | Automated unit and integration testing |

## 17. Conclusion

The project provides descriptive and exploratory insights within the scope of the available dataset.

Its findings should support hypothesis generation, business investigation and controlled decision-making rather than unsupported causal or financial conclusions.

All recommendations require appropriate business validation before implementation.