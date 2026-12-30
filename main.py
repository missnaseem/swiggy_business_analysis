from importlib import import_module

module = import_module("02_src.m01_Dataloading")

df = module.load_data()

print("Dataset loaded successfully!")
print(df.head().to_string(index=False))

import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

profiling = import_module("02_src.m02_data_profiling")

profiling.profile_data(df)


cleaning = import_module("02_src.m03_data_cleaning")

df = cleaning.clean_data(df)

features = import_module(
    "02_src.m04_feature_engineering"
)

df = features.engineer_features(df)

kpi = import_module("02_src.m05_kpi_calculation")

kpi_summary = kpi.calculate_kpis(df)


univariate = import_module(
    "02_src.m06_univariate_analysis"
)

univariate.univariate_analysis(df)


bivariate = import_module(
    "02_src.m07_bivariate_analysis"
)

bivariate.bivariate_analysis(df)

multivariate = import_module(
    "02_src.m08_multivariate_analysis"
)

multivariate.multivariate_analysis(df)


temporal = import_module(
    "02_src.m09_temporal_analysis"
)

temporal.temporal_analysis(df)

customer = import_module(
    "02_src.m10_customer_analysis"
)

customer.customer_analysis(df)


delivery = import_module(
    "02_src.m11_delivery_analysis"
)

delivery.delivery_analysis(df)


from config.settings import (
    CHARTS_DIR,
    REPORTS_DIR,
    PROCESSED_DATA_DIR
)

print("\n========== FINAL PROJECT VALIDATION ==========")

assert len(df) == 15000, "Record count mismatch"

assert df["Order_ID"].is_unique, "Duplicate Order IDs"

assert df.isnull().sum().sum() == 0, "Missing values detected"

assert len(df.columns) == 38, "Column count mismatch"

assert df["Order_Status"].isin(
    ["Delivered", "Cancelled", "Returned"]
).all(), "Invalid order status"

assert df["Rating"].between(1, 5).all(), "Invalid ratings"

assert df["Discount_Anomaly_Flag"].sum() == 1, \
    "Discount anomaly count mismatch"

assert (
    PROCESSED_DATA_DIR / "cleaned_swiggy_data.csv"
).is_file(), "Processed dataset missing"

print("All dataset validation checks passed!")

print("Total Records:", len(df))

print("Total Features:", len(df.columns))

print(
    "Charts Generated:",
    len(list(CHARTS_DIR.rglob("*.png")))
)

print(
    "Reports Generated:",
    len(list(REPORTS_DIR.rglob("*.csv")))
)

print("\n========== PROJECT EXECUTION SUCCESSFUL ==========")