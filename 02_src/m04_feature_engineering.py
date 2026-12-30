import pandas as pd
import numpy as np

from config.settings import PROCESSED_DATA_DIR


def engineer_features(df):

    df = df.copy()

    # Date and time features
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month_name()
    df["Month_Number"] = df["Order_Date"].dt.month
    df["Quarter"] = df["Order_Date"].dt.quarter
    df["Day"] = df["Order_Date"].dt.day_name()
    df["Day_Number"] = df["Order_Date"].dt.dayofweek
    df["Hour"] = df["Order_DateTime"].dt.hour

    # Weekday and weekend classification
    df["Day_Type"] = np.where(
        df["Day_Number"] >= 5,
        "Weekend",
        "Weekday"
    )

    # Ordering time classification
    df["Time_Period"] = pd.cut(
        df["Hour"],
        bins=[-1, 5, 11, 15, 18, 23],
        labels=[
            "Late Night",
            "Morning",
            "Afternoon",
            "Evening",
            "Night"
        ]
    )

    # Delivery time classification
    df["Delivery_Category"] = pd.cut(
        df["Delivery_Time"],
        bins=[0, 30, 45, 60, np.inf],
        labels=[
            "Fast",
            "Moderate",
            "Slow",
            "Very Slow"
        ]
    )

    # Customer rating classification
    df["Rating_Category"] = pd.cut(
        df["Rating"],
        bins=[0, 2, 3, 4, 5],
        labels=[
            "Poor",
            "Fair",
            "Good",
            "Excellent"
        ]
    )

    # Discount classification
    df["Discount_Status"] = np.where(
        df["Discount"] > 0,
        "Discounted",
        "Non-Discounted"
    )

    # Discount-to-order-value ratio
    df["Discount_Percentage"] = (
        df["Discount"] / df["Order_Value"] * 100
    ).round(2)

    # Customer order frequency
    df["Customer_Order_Count"] = (
        df.groupby("Customer_ID")["Order_ID"]
        .transform("count")
    )

    # Customer classification
    df["Customer_Type"] = np.where(
        df["Customer_Order_Count"] > 1,
        "Repeat Customer",
        "Single-Order Customer"
    )

    # Save processed dataset
    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        PROCESSED_DATA_DIR / "cleaned_swiggy_data.csv"
    )

    df.to_csv(output_file, index=False)

    print("\n--- FEATURE ENGINEERING COMPLETED ---")
    print("Total Records:", df.shape[0])
    print("Total Columns:", df.shape[1])
    print("Missing Values:", df.isnull().sum().sum())
    print("Processed dataset saved:", output_file)

    return df