import pandas as pd


def clean_data(df):

    df = df.copy()

    # Remove unnecessary whitespace
    for column in df.select_dtypes(include=["str", "object"]).columns:
        df[column] = df[column].str.strip()

    # Convert date column
    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"],
        format="%Y-%m-%d",
        errors="raise"
    )

    # Create combined datetime column
    df["Order_DateTime"] = pd.to_datetime(
        df["Order_Date"].dt.strftime("%Y-%m-%d")
        + " " + df["Order_Time"],
        format="%Y-%m-%d %H:%M",
        errors="raise"
    )

    # Discount anomaly flag
    df["Discount_Anomaly_Flag"] = (
        df["Discount"] > df["Order_Value"]
    )

    # IQR outlier flags
    numerical_columns = [
        "Order_Value",
        "Delivery_Time",
        "Rating",
        "Distance_km",
        "Discount",
        "Delivery_Fee"
    ]

    for column in numerical_columns:

        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df[f"{column}_Outlier_Flag"] = (
            (df[column] < lower) |
            (df[column] > upper)
        )

    print("\n--- DATA CLEANING COMPLETED ---")
    print("Total Records:", df.shape[0])
    print("Total Columns:", df.shape[1])
    print("Missing Values:", df.isnull().sum().sum())

    return df