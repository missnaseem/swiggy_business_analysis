import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def customer_analysis(df):

    chart_dir = CHARTS_DIR / "05_Customer"
    report_dir = REPORTS_DIR / "05_Customer"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    print("\n========== CUSTOMER ANALYSIS ==========")

    # 1. Customer-level aggregation

    customers = (
        df.groupby("Customer_ID")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Total_Order_Value=("Order_Value", "sum"),
            Average_Order_Value=("Order_Value", "mean"),
            Total_Discount=("Discount", "sum")
        )
        .reset_index()
    )

    customers["Customer_Type"] = np.where(
        customers["Total_Orders"] > 1,
        "Repeat Customer",
        "Single-Order Customer"
    )

    customers.round(2).to_csv(
        report_dir / "01_customer_profiles.csv",
        index=False
    )

    # 2. Customer segment performance

    segments = (
        customers.groupby("Customer_Type")
        .agg(
            Total_Customers=("Customer_ID", "count"),
            Total_Orders=("Total_Orders", "sum"),
            Total_Order_Value=("Total_Order_Value", "sum"),
            Average_Customer_Value=("Total_Order_Value", "mean")
        )
        .reset_index()
    )

    segments["Customer_Share_Percentage"] = (
        segments["Total_Customers"]
        / len(customers) * 100
    )

    segments["Order_Value_Share_Percentage"] = (
        segments["Total_Order_Value"]
        / df["Order_Value"].sum() * 100
    )

    segments = segments.round(2)

    segments.to_csv(
        report_dir / "02_customer_segments.csv",
        index=False
    )

    print("\n--- CUSTOMER SEGMENT PERFORMANCE ---")
    print(segments.to_string(index=False))

    plt.figure(figsize=(9, 6))

    ax = sns.barplot(
        data=segments,
        x="Customer_Type",
        y="Total_Customers",
        color="#FC8019"
    )

    ax.bar_label(ax.containers[0], padding=3)

    plt.title("Customer Segmentation")
    plt.margins(y=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "01_customer_segmentation.png",
        dpi=300
    )

    plt.close()

    # 3. Customer order frequency

    frequency = (
        customers["Total_Orders"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    frequency.columns = [
        "Orders_Per_Customer",
        "Total_Customers"
    ]

    frequency.to_csv(
        report_dir / "03_customer_frequency.csv",
        index=False
    )

    print("\n--- CUSTOMER ORDER FREQUENCY ---")
    print(frequency.to_string(index=False))

    plt.figure(figsize=(9, 6))

    sns.barplot(
        data=frequency,
        x="Orders_Per_Customer",
        y="Total_Customers",
        color="#FC8019"
    )

    plt.title("Customer Order Frequency")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "02_customer_frequency.png",
        dpi=300
    )

    plt.close()

    # 4. Discount performance

    discount_summary = (
        df.groupby("Discount_Status")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Order_Value=("Order_Value", "mean"),
            Total_Order_Value=("Order_Value", "sum"),
            Average_Discount=("Discount", "mean")
        )
        .round(2)
        .reset_index()
    )

    discount_summary.to_csv(
        report_dir / "04_discount_performance.csv",
        index=False
    )

    print("\n--- DISCOUNT PERFORMANCE ---")
    print(discount_summary.to_string(index=False))

    plt.figure(figsize=(9, 6))

    ax = sns.barplot(
        data=discount_summary,
        x="Discount_Status",
        y="Average_Order_Value",
        color="#FC8019"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.title("Average Order Value by Discount Status")
    plt.margins(y=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "03_discount_performance.png",
        dpi=300
    )

    plt.close()

    print("\nCUSTOMER ANALYSIS COMPLETED")