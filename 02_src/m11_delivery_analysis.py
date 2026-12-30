import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def delivery_analysis(df):

    chart_dir = CHARTS_DIR / "06_Delivery"
    report_dir = REPORTS_DIR / "06_Delivery"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    delivered = df[
        df["Order_Status"] == "Delivered"
    ].copy()

    print("\n========== DELIVERY ANALYSIS ==========")

    # 1. Delivery efficiency

    delivery_summary = (
        delivered.groupby(
            "Delivery_Category",
            observed=True
        )
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Delivery_Time=("Delivery_Time", "mean"),
            Average_Rating=("Rating", "mean"),
            Average_Distance=("Distance_km", "mean")
        )
        .reset_index()
    )

    delivery_summary["Order_Share_Percentage"] = (
        delivery_summary["Total_Orders"]
        / len(delivered) * 100
    )

    delivery_summary = delivery_summary.round(2)

    delivery_summary.to_csv(
        report_dir / "01_delivery_efficiency.csv",
        index=False
    )

    print("\n--- DELIVERY EFFICIENCY ---")
    print(delivery_summary.to_string(index=False))

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=delivery_summary,
        x="Delivery_Category",
        y="Average_Rating",
        color="#FC8019"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.ylim(0, 5)
    plt.title("Customer Rating by Delivery Category")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "01_delivery_category_rating.png",
        dpi=300
    )

    plt.close()

    # 2. Distance-based delivery performance

    delivered["Distance_Category"] = pd.cut(
        delivered["Distance_km"],
        bins=[0, 3, 6, 10, np.inf],
        labels=[
            "0-3 km",
            "3-6 km",
            "6-10 km",
            "Above 10 km"
        ]
    )

    distance_summary = (
        delivered.groupby(
            "Distance_Category",
            observed=True
        )
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Delivery_Time=("Delivery_Time", "mean"),
            Average_Delivery_Fee=("Delivery_Fee", "mean"),
            Average_Rating=("Rating", "mean")
        )
        .round(2)
        .reset_index()
    )

    distance_summary.to_csv(
        report_dir / "02_distance_performance.csv",
        index=False
    )

    print("\n--- DISTANCE PERFORMANCE ---")
    print(distance_summary.to_string(index=False))

    plt.figure(figsize=(10, 6))

    ax = sns.barplot(
        data=distance_summary,
        x="Distance_Category",
        y="Average_Delivery_Time",
        color="#FC8019"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.title("Delivery Time by Distance Category")
    plt.margins(y=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "02_distance_delivery_time.png",
        dpi=300
    )

    plt.close()

    # 3. City-wise order fulfilment

    city_status = pd.crosstab(
        df["City"],
        df["Order_Status"]
    ).reindex(
        columns=["Delivered", "Cancelled", "Returned"],
        fill_value=0
    )

    city_status["Total_Orders"] = (
        city_status.sum(axis=1)
    )

    city_status["Delivery_Success_Rate"] = (
        city_status["Delivered"]
        / city_status["Total_Orders"] * 100
    )

    city_status["Cancellation_Rate"] = (
        city_status["Cancelled"]
        / city_status["Total_Orders"] * 100
    )

    city_status["Return_Rate"] = (
        city_status["Returned"]
        / city_status["Total_Orders"] * 100
    )

    city_status = city_status.round(2)

    city_status.to_csv(
        report_dir / "03_city_order_fulfilment.csv"
    )

    print("\n--- CITY ORDER FULFILMENT ---")
    print(city_status.to_string())

    city_status[
        ["Delivery_Success_Rate",
         "Cancellation_Rate",
         "Return_Rate"]
    ].plot(
        kind="barh",
        stacked=True,
        figsize=(12, 7),
        color=["#00897B", "#E53935", "#FC8019"]
    )

    plt.title("City-wise Order Fulfilment Rates")
    plt.xlabel("Percentage")
    plt.ylabel("City")

    plt.legend(
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    plt.tight_layout()

    plt.savefig(
        chart_dir / "03_city_order_fulfilment.png",
        dpi=300
    )

    plt.close()

    print("\nDELIVERY ANALYSIS COMPLETED")