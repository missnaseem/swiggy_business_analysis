import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def multivariate_analysis(df):

    chart_dir = CHARTS_DIR / "03_Multivariate"
    report_dir = REPORTS_DIR / "03_Multivariate"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    delivered = df[df["Order_Status"] == "Delivered"]

    print("\n========== OBJECTIVE 3 ==========")
    print("MULTIVARIATE ANALYSIS")

    # 1. Average order value by city and food category

    city_category_value = pd.pivot_table(
        df,
        index="City",
        columns="Food_Category",
        values="Order_Value",
        aggfunc="mean"
    ).round(2)

    city_category_value.to_csv(
        report_dir / "01_city_category_order_value.csv"
    )

    plt.figure(figsize=(15, 8))

    sns.heatmap(
        city_category_value,
        annot=True,
        fmt=".0f",
        cmap="YlOrBr",
        linewidths=0.5
    )

    plt.title("Average Order Value by City and Food Category")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "01_city_category_order_value.png",
        dpi=300
    )

    plt.close()

    print("\n--- CITY AND CATEGORY ORDER VALUE ---")
    print(city_category_value.to_string())

    # 2. City-wise delivery performance

    city_delivery = (
        delivered.groupby("City")
        .agg(
            Delivered_Orders=("Order_ID", "count"),
            Average_Delivery_Time=("Delivery_Time", "mean"),
            Median_Delivery_Time=("Delivery_Time", "median"),
            Average_Distance=("Distance_km", "mean"),
            Average_Rating=("Rating", "mean"),
            Average_Delivery_Fee=("Delivery_Fee", "mean")
        )
        .round(2)
        .sort_values(
            "Average_Delivery_Time",
            ascending=False
        )
        .reset_index()
    )

    city_delivery.to_csv(
        report_dir / "02_city_delivery_performance.csv",
        index=False
    )

    print("\n--- CITY DELIVERY PERFORMANCE ---")
    print(city_delivery.to_string(index=False))

    plt.figure(figsize=(11, 6))

    ax = sns.barplot(
        data=city_delivery,
        x="Average_Delivery_Time",
        y="City",
        color="#FC8019"
    )

    ax.bar_label(
        ax.containers[0],
        fmt="%.2f",
        padding=3
    )

    plt.title("Average Delivery Time by City")
    plt.margins(x=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "02_city_delivery_performance.png",
        dpi=300
    )

    plt.close()

    # 3. Customer ratings across cities and categories

    city_category_rating = pd.pivot_table(
        delivered,
        index="City",
        columns="Food_Category",
        values="Rating",
        aggfunc="mean"
    ).round(3)

    city_category_rating.to_csv(
        report_dir / "03_city_category_ratings.csv"
    )

    plt.figure(figsize=(15, 8))

    sns.heatmap(
        city_category_rating,
        annot=True,
        fmt=".2f",
        cmap="RdYlGn",
        vmin=1,
        vmax=5,
        linewidths=0.5
    )

    plt.title("Average Rating by City and Food Category")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "03_city_category_ratings.png",
        dpi=300
    )

    plt.close()

    print("\n--- CITY AND CATEGORY RATINGS ---")
    print(city_category_rating.to_string())

    # 4. Food category demand across cities

    city_category_orders = pd.crosstab(
        df["City"],
        df["Food_Category"]
    )

    city_category_orders.to_csv(
        report_dir / "04_city_category_orders.csv"
    )

    city_category_orders.plot(
        kind="bar",
        stacked=True,
        figsize=(14, 8),
        colormap="tab20"
    )

    plt.title("Food Category Demand Across Cities")
    plt.xlabel("City")
    plt.ylabel("Total Orders")
    plt.xticks(rotation=45, ha="right")

    plt.legend(
        title="Food Category",
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    plt.tight_layout()

    plt.savefig(
        chart_dir / "04_city_category_demand.png",
        dpi=300
    )

    plt.close()

    # 5. Top 3 food categories in each city

    top_categories = (
        df.groupby(["City", "Food_Category"])
        .size()
        .reset_index(name="Total_Orders")
        .sort_values(
            ["City", "Total_Orders", "Food_Category"],
            ascending=[True, False, True]
        )
        .groupby("City")
        .head(3)
        .copy()
    )

    top_categories["Rank"] = (
        top_categories.groupby("City").cumcount() + 1
    )

    top_categories.to_csv(
        report_dir / "05_top_categories_by_city.csv",
        index=False
    )

    print("\n--- TOP FOOD CATEGORIES BY CITY ---")

    print(
        top_categories[top_categories["Rank"] == 1]
        .to_string(index=False)
    )

    # 6. Top 3 restaurants in each city

    top_restaurants = (
        df.groupby(["City", "Restaurant_Name"])
        .size()
        .reset_index(name="Total_Orders")
        .sort_values(
            ["City", "Total_Orders", "Restaurant_Name"],
            ascending=[True, False, True]
        )
        .groupby("City")
        .head(3)
        .copy()
    )

    top_restaurants["Rank"] = (
        top_restaurants.groupby("City").cumcount() + 1
    )

    top_restaurants.to_csv(
        report_dir / "06_top_restaurants_by_city.csv",
        index=False
    )

    leading_restaurants = top_restaurants[
        top_restaurants["Rank"] == 1
    ].copy()

    leading_restaurants["Label"] = (
        leading_restaurants["City"]
        + " - "
        + leading_restaurants["Restaurant_Name"]
    )

    print("\n--- LEADING RESTAURANTS BY CITY ---")
    print(leading_restaurants.drop(columns="Label")
          .to_string(index=False))

    plt.figure(figsize=(12, 7))

    ax = sns.barplot(
        data=leading_restaurants,
        x="Total_Orders",
        y="Label",
        color="#FC8019"
    )

    ax.bar_label(ax.containers[0], padding=3)

    plt.title("Leading Restaurant in Each City")
    plt.ylabel("City and Restaurant")
    plt.xlabel("Total Orders")
    plt.margins(x=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "05_leading_restaurants.png",
        dpi=300
    )

    plt.close()

    print("\nOBJECTIVE 3 COMPLETED")
    print("Charts saved:", chart_dir)
    print("Reports saved:", report_dir)