def profile_data(df):

    print("\n========== DATA PROFILING ==========")

    print("Total Records:", df.shape[0])
    print("Total Columns:", df.shape[1])

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

    print("\n--- DUPLICATE RECORDS ---")
    print(df.duplicated().sum())

    print("\n--- DUPLICATE ORDER IDs ---")
    print(df["Order_ID"].duplicated().sum())

    print("\n--- UNIQUE VALUE COUNT ---")
    print(df.nunique())

    print("\n--- CATEGORICAL VALUES ---")

    columns = [
        "City",
        "Food_Category",
        "Payment_Method",
        "Order_Status"
    ]

    for column in columns:
        print("\n", column)
        print(df[column].unique())

        print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe().round(2).T)


    print("\n--- DATA VALIDITY CHECKS ---")

    print("Invalid Order Values:",
          (df["Order_Value"] <= 0).sum())

    print("Invalid Delivery Times:",
          (df["Delivery_Time"] <= 0).sum())

    print("Invalid Ratings:",
          ((df["Rating"] < 1) | (df["Rating"] > 5)).sum())

    print("Invalid Distances:",
          (df["Distance_km"] <= 0).sum())

    print("Negative Discounts:",
          (df["Discount"] < 0).sum())

    print("Negative Delivery Fees:",
          (df["Delivery_Fee"] < 0).sum())

    print("Discount Exceeding Order Value:",
          (df["Discount"] > df["Order_Value"]).sum())

    print("\n--- DISCOUNT ANOMALY ---")

    anomaly = df[df["Discount"] > df["Order_Value"]]

    print(anomaly.to_string(index=False))

    print("\n--- IQR OUTLIER DETECTION ---")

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

        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        outliers = df[
            (df[column] < lower_bound) |
            (df[column] > upper_bound)
        ]

        print(f"\nColumn: {column}")
        print(f"Q1: {Q1:.2f}")
        print(f"Q3: {Q3:.2f}")
        print(f"IQR: {IQR:.2f}")
        print(f"Lower Bound: {lower_bound:.2f}")
        print(f"Upper Bound: {upper_bound:.2f}")
        print(f"Outlier Count: {len(outliers)}")