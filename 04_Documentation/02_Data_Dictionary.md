# Data Dictionary – Swiggy Food Delivery Data Analysis

## 1. Dataset Information

| Attribute | Description |
|---|---|
| Total Records | 15,000 |
| Original Features | 15 |
| Engineered and Validation Features | 23 |
| Total Processed Features | 38 |
| Granularity | One record per order |
| Primary Identifier | Order_ID |
| Missing Values | 0 |
| Duplicate Order IDs | 0 |
| Analysis Period | January–December 2025 |

## 2. Original Dataset Features

| No. | Column Name | Data Type | Description |
|---|---|---|---|
| 1 | Order_ID | String | Unique identifier assigned to each order. |
| 2 | Customer_ID | String | Identifier assigned to each customer. |
| 3 | City | String | City associated with the order. |
| 4 | Restaurant_Name | String | Name of the restaurant associated with the order. |
| 5 | Food_Category | String | Cuisine or food category associated with the order. |
| 6 | Order_Date | Date | Calendar date on which the order was placed. |
| 7 | Order_Time | String | Recorded time at which the order was placed. |
| 8 | Order_Value | Float | Recorded monetary value of the order. |
| 9 | Delivery_Time | Float | Recorded delivery duration. |
| 10 | Rating | Float | Recorded customer rating on a scale of 1 to 5. |
| 11 | Payment_Method | String | Payment method associated with the order. |
| 12 | Order_Status | String | Recorded fulfilment status of the order. |
| 13 | Distance_km | Float | Delivery distance measured in kilometres. |
| 14 | Discount | Float | Recorded monetary discount associated with the order. |
| 15 | Delivery_Fee | Float | Recorded delivery charge associated with the order. |

## 3. Data Quality and Validation Features

These features were created during data cleaning and statistical outlier detection.

| No. | Column Name | Data Type | Description |
|---|---|---|---|
| 16 | Order_DateTime | Datetime | Combined order date and order time. |
| 17 | Discount_Anomaly_Flag | Boolean | Identifies records where the discount exceeds the recorded order value. |
| 18 | Order_Value_Outlier_Flag | Boolean | Identifies statistical outliers in order value. |
| 19 | Delivery_Time_Outlier_Flag | Boolean | Identifies statistical outliers in delivery duration. |
| 20 | Rating_Outlier_Flag | Boolean | Identifies statistical outliers in customer ratings. |
| 21 | Distance_km_Outlier_Flag | Boolean | Identifies statistical outliers in delivery distance. |
| 22 | Discount_Outlier_Flag | Boolean | Identifies statistical outliers in discount amounts. |
| 23 | Delivery_Fee_Outlier_Flag | Boolean | Identifies statistical outliers in delivery charges. |

### Outlier Detection Method

The Interquartile Range (IQR) method was used to identify statistical outliers.

- IQR = Q3 − Q1
- Lower Bound = Q1 − (1.5 × IQR)
- Upper Bound = Q3 + (1.5 × IQR)

Values outside these boundaries were flagged as outliers.

Outliers were retained in the dataset because statistical extremity does not necessarily indicate invalid data.

## 4. Engineered Analytical Features

| No. | Column Name | Data Type | Description |
|---|---|---|---|
| 24 | Year | Integer | Calendar year extracted from the order date. |
| 25 | Month | String | Calendar month name extracted from the order date. |
| 26 | Month_Number | Integer | Numerical representation of the month, ranging from 1 to 12. |
| 27 | Quarter | Integer | Calendar quarter, ranging from 1 to 4. |
| 28 | Day | String | Name of the day of the week. |
| 29 | Day_Number | Integer | Numerical day of the week, with Monday represented by 0 and Sunday by 6. |
| 30 | Hour | Integer | Hour extracted from the order timestamp, ranging from 0 to 23. |
| 31 | Day_Type | String | Classification of the order date as Weekday or Weekend. |
| 32 | Time_Period | Category | Classification of order time into predefined time periods. |
| 33 | Delivery_Category | Category | Classification of delivery duration into performance categories. |
| 34 | Rating_Category | Category | Classification of numerical ratings into satisfaction categories. |
| 35 | Discount_Status | String | Indicates whether an order received a positive recorded discount. |
| 36 | Discount_Percentage | Float | Recorded discount expressed as a percentage of order value. |
| 37 | Customer_Order_Count | Integer | Total recorded orders associated with a customer during the analysis period. |
| 38 | Customer_Type | String | Classification of customers based on recorded order frequency. |

## 5. Categorical Feature Definitions

### 5.1 Order Status

| Category | Description |
|---|---|
| Delivered | Order recorded as successfully delivered. |
| Cancelled | Order recorded as cancelled. |
| Returned | Order recorded as returned. |

### 5.2 Payment Method

| Category |
|---|
| UPI |
| Credit Card |
| Debit Card |
| Cash |
| Wallet |

### 5.3 Food Category

| Category |
|---|
| North Indian |
| South Indian |
| Biryani |
| Chinese |
| Burgers |
| Pizza |
| Desserts |
| Street Food |
| Healthy |
| Continental |

### 5.4 Geographical Coverage

| City |
|---|
| Ahmedabad |
| Bengaluru |
| Chennai |
| Delhi |
| Hyderabad |
| Jaipur |
| Kolkata |
| Lucknow |
| Mumbai |
| Pune |

## 6. Feature Classification Rules

### 6.1 Time Period

| Category | Time Range |
|---|---|
| Late Night | 00:00–05:59 |
| Morning | 06:00–11:59 |
| Afternoon | 12:00–15:59 |
| Evening | 16:00–18:59 |
| Night | 19:00–23:59 |

### 6.2 Delivery Category

| Category | Delivery Duration |
|---|---|
| Fast | Greater than 0 and up to 30 |
| Moderate | Greater than 30 and up to 45 |
| Slow | Greater than 45 and up to 60 |
| Very Slow | Greater than 60 |

These thresholds are custom analytical classifications and do not represent verified official Swiggy service-level standards.

### 6.3 Rating Category

| Category | Rating Range |
|---|---|
| Poor | 1.0–2.0 |
| Fair | Greater than 2.0 and up to 3.0 |
| Good | Greater than 3.0 and up to 4.0 |
| Excellent | Greater than 4.0 and up to 5.0 |

### 6.4 Customer Type

| Category | Classification Rule |
|---|---|
| Single-Order Customer | Customer_Order_Count = 1 |
| Repeat Customer | Customer_Order_Count > 1 |

### 6.5 Discount Status

| Category | Classification Rule |
|---|---|
| Discounted | Discount > 0 |
| Non-Discounted | Discount = 0 |

### 6.6 Day Type

| Category | Classification Rule |
|---|---|
| Weekday | Monday to Friday |
| Weekend | Saturday and Sunday |

## 7. Derived Feature Formulas

| Feature | Calculation |
|---|---|
| Discount_Percentage | (Discount / Order_Value) × 100 |
| Customer_Order_Count | Count of Order_ID grouped by Customer_ID |
| Discount_Anomaly_Flag | Discount > Order_Value |
| Order_DateTime | Combination of Order_Date and Order_Time |
| Outlier Flags | Value below the lower IQR bound or above the upper IQR bound |

## 8. Temporary Analytical Features

The following feature was created during delivery analysis and was not added to the saved 38-column processed dataset.

### Distance_Category

| Category | Classification Rule |
|---|---|
| 0–3 km | Greater than 0 and up to 3 km |
| 3–6 km | Greater than 3 and up to 6 km |
| 6–10 km | Greater than 6 and up to 10 km |
| Above 10 km | Greater than 10 km |

## 9. Data Interpretation Notes

- Order_ID serves as the unique record identifier.
- Customer_ID may occur multiple times because customers can place multiple orders.
- Customer classifications represent behaviour within the observed analysis period, not lifetime customer behaviour.
- Outlier flags indicate statistical anomalies rather than confirmed data errors.
- One discount anomaly was identified, flagged and retained.
- Currency and delivery duration units have not been independently confirmed.
- The definition of Order_Value as a gross or net monetary amount has not been verified.
- Delivery and customer satisfaction analyses primarily use successfully delivered orders.
- Engineered classification thresholds were selected for analytical purposes.
- Logical data types are documented here. Physical data types may differ when the processed CSV file is reloaded into Python.

## 10. Data Dictionary Summary

| Feature Group | Total Features |
|---|---:|
| Original Dataset Features | 15 |
| Data Quality and Validation Features | 8 |
| Engineered Analytical Features | 15 |
| Total Processed Features | 38 |

All 38 processed features are documented to support analytical transparency, reproducibility and consistent interpretation of project results.