import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def temporal_analysis(df):

    chart_dir = CHARTS_DIR / "04_Temporal"
    report_dir = REPORTS_DIR / "04_Temporal"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    orange = "#FC8019"

    print("\n========== OBJECTIVE 4 ==========")
    print("TEMPORAL ANALYSIS")

    # 1. Monthly performance

    monthly = (
        df.groupby(["Year", "Month_Number", "Month"])
        .agg(
            Total_Orders=("Order_ID", "count"),
            Total_Order_Value=("Order_Value", "sum"),
            Average_Order_Value=("Order_Value", "mean")
        )
        .round(2)
        .reset_index()
        .sort_values(["Year", "Month_Number"])
    )

    monthly.to_csv(
        report_dir / "01_monthly_performance.csv",
        index=False
    )

    print("\n--- MONTHLY PERFORMANCE ---")
    print(monthly.to_string(index=False))

    monthly["Period"] = (
        monthly["Month"].str[:3]
        + " "
        + monthly["Year"].astype(str)
    )

    plt.figure(figsize=(12, 6))

    plt.plot(
        monthly["Period"],
        monthly["Total_Orders"],
        marker="o",
        color=orange,
        linewidth=2.5
    )

    plt.title("Monthly Order Volume Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Orders")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "01_monthly_orders.png",
        dpi=300
    )

    plt.close()

    # 2. Monthly order value trend

    plt.figure(figsize=(12, 6))

    plt.plot(
        monthly["Period"],
        monthly["Total_Order_Value"],
        marker="o",
        color=orange,
        linewidth=2.5
    )

    plt.title("Monthly Total Order Value")
    plt.xlabel("Month")
    plt.ylabel("Total Order Value")
    plt.ticklabel_format(style="plain", axis="y")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "02_monthly_order_value.png",
        dpi=300
    )

    plt.close()

    # 3. Day-wise order demand

    day_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    daily_summary = (
        df.groupby("Day")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Order_Value=("Order_Value", "mean"),
            Observed_Days=("Order_Date", "nunique")
        )
        .reindex(day_order)
        .reset_index()
    )

    daily_summary["Average_Orders_Per_Day"] = (
        daily_summary["Total_Orders"]
        / daily_summary["Observed_Days"]
    )

    daily_summary = daily_summary.round(2)

    daily_summary.to_csv(
        report_dir / "02_daywise_demand.csv",
        index=False
    )

    print("\n--- DAY-WISE DEMAND ---")
    print(daily_summary.to_string(index=False))

    plt.figure(figsize=(11, 6))

    ax = sns.barplot(
        data=daily_summary,
        x="Day",
        y="Average_Orders_Per_Day",
        color=orange
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.title("Average Daily Orders by Day of Week")
    plt.xticks(rotation=30)
    plt.margins(y=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "03_daywise_demand.png",
        dpi=300
    )

    plt.close()

    # 4. Hourly demand

    hourly = (
        df.groupby("Hour")
        .size()
        .reindex(range(24), fill_value=0)
        .reset_index(name="Total_Orders")
    )

    hourly.to_csv(
        report_dir / "03_hourly_demand.csv",
        index=False
    )

    print("\n--- TOP 5 PEAK HOURS ---")

    print(
        hourly.nlargest(5, "Total_Orders")
        .to_string(index=False)
    )

    plt.figure(figsize=(12, 6))

    plt.plot(
        hourly["Hour"],
        hourly["Total_Orders"],
        marker="o",
        color=orange,
        linewidth=2.5
    )

    plt.xticks(range(24))
    plt.title("Hourly Order Demand")
    plt.xlabel("Hour of Day")
    plt.ylabel("Total Orders")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "04_hourly_demand.png",
        dpi=300
    )

    plt.close()

    # 5. Weekday vs weekend

    day_type = (
        df.groupby("Day_Type")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Order_Value=("Order_Value", "mean"),
            Observed_Days=("Order_Date", "nunique")
        )
        .reset_index()
    )

    day_type["Average_Orders_Per_Day"] = (
        day_type["Total_Orders"]
        / day_type["Observed_Days"]
    )

    day_type = day_type.round(2)

    day_type.to_csv(
        report_dir / "04_weekday_weekend.csv",
        index=False
    )

    print("\n--- WEEKDAY VS WEEKEND ---")
    print(day_type.to_string(index=False))

    plt.figure(figsize=(8, 6))

    ax = sns.barplot(
        data=day_type,
        x="Day_Type",
        y="Average_Orders_Per_Day",
        color=orange
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.title("Weekday vs Weekend Average Daily Demand")
    plt.margins(y=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "05_weekday_weekend.png",
        dpi=300
    )

    plt.close()

    # 6. Food preferences by time period

    periods = [
        "Late Night",
        "Morning",
        "Afternoon",
        "Evening",
        "Night"
    ]

    period_category = pd.crosstab(
        df["Food_Category"],
        df["Time_Period"]
    ).reindex(columns=periods, fill_value=0)

    period_category.to_csv(
        report_dir / "05_food_category_time_period.csv"
    )

    print("\n--- FOOD PREFERENCES BY TIME PERIOD ---")
    print(period_category.to_string())

    plt.figure(figsize=(11, 8))

    sns.heatmap(
        period_category,
        annot=True,
        fmt="d",
        cmap="YlOrBr",
        linewidths=0.5
    )

    plt.title("Food Category Demand by Time Period")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "06_food_category_time_period.png",
        dpi=300
    )

    plt.close()

    # 7. Day and hour demand heatmap

    day_hour = pd.crosstab(
        df["Day"],
        df["Hour"]
    ).reindex(
        index=day_order,
        columns=range(24),
        fill_value=0
    )

    day_hour.to_csv(
        report_dir / "06_day_hour_demand.csv"
    )

    plt.figure(figsize=(17, 7))

    sns.heatmap(
        day_hour,
        annot=True,
        fmt="d",
        cmap="YlOrBr",
        linewidths=0.3
    )

    plt.title("Order Demand by Day and Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Day of Week")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "07_day_hour_heatmap.png",
        dpi=300
    )

    plt.close()

    # 8. Daily trends and moving average

    daily_trend = (
        df.groupby("Order_Date")
        .size()
        .reset_index(name="Total_Orders")
        .sort_values("Order_Date")
    )

    daily_trend["Moving_Average_7_Days"] = (
        daily_trend["Total_Orders"]
        .rolling(window=7, min_periods=7)
        .mean()
        .round(2)
    )

    daily_trend.to_csv(
        report_dir / "07_daily_order_trends.csv",
        index=False
    )

    print("\n--- TOP 5 ORDER DATES ---")

    print(
        daily_trend.nlargest(5, "Total_Orders")
        .to_string(index=False)
    )

    plt.figure(figsize=(15, 6))

    plt.plot(
        daily_trend["Order_Date"],
        daily_trend["Total_Orders"],
        color=orange,
        alpha=0.35,
        label="Daily Orders"
    )

    plt.plot(
        daily_trend["Order_Date"],
        daily_trend["Moving_Average_7_Days"],
        color="#263238",
        linewidth=2,
        label="7-Day Moving Average"
    )

    plt.title("Daily Order Trends and Moving Average")
    plt.xlabel("Date")
    plt.ylabel("Total Orders")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        chart_dir / "08_daily_order_trends.png",
        dpi=300
    )

    plt.close()

    print("\nOBJECTIVE 4 COMPLETED")
    print("Charts saved:", chart_dir)
    print("Reports saved:", report_dir)