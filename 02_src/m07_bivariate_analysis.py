import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def bivariate_analysis(df):

    chart_dir = CHARTS_DIR / "02_Bivariate"
    report_dir = REPORTS_DIR / "02_Bivariate"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    delivered = df[df["Order_Status"] == "Delivered"]

    print("\n========== OBJECTIVE 2 ==========")
    print("BIVARIATE ANALYSIS")

    # 1. Numerical relationships

    relationships = [
        (
            "Order_Value",
            "Delivery_Time",
            "Order Value vs Delivery Time"
        ),
        (
            "Delivery_Time",
            "Rating",
            "Delivery Time vs Customer Rating"
        ),
        (
            "Distance_km",
            "Delivery_Time",
            "Distance vs Delivery Time"
        )
    ]

    correlation_results = []

    for number, (x, y, title) in enumerate(
        relationships, start=1
    ):

        correlation = delivered[x].corr(delivered[y])

        correlation_results.append({
            "Variable_1": x,
            "Variable_2": y,
            "Pearson_Correlation": round(correlation, 4)
        })

        print(f"\n{title}")
        print(f"Correlation: {correlation:.4f}")

        plt.figure(figsize=(10, 6))

        sns.regplot(
            data=delivered,
            x=x,
            y=y,
            scatter_kws={
                "alpha": 0.2,
                "s": 15,
                "color": "#FC8019"
            },
            line_kws={
                "color": "#263238"
            },
            ci=None
        )

        plt.title(
            f"{title}\n"
            f"Pearson Correlation: {correlation:.4f}"
        )

        plt.xlabel(x.replace("_", " "))
        plt.ylabel(y.replace("_", " "))
        plt.tight_layout()

        plt.savefig(
            chart_dir / f"{number:02d}_{x}_vs_{y}.png",
            dpi=300
        )

        plt.close()

    pd.DataFrame(correlation_results).to_csv(
        report_dir / "01_relationship_summary.csv",
        index=False
    )

    # 2. Average order value by city

    city_summary = (
        df.groupby("City")
        .agg(
            Total_Orders=("Order_ID", "count"),
            Average_Order_Value=("Order_Value", "mean")
        )
        .round(2)
        .sort_values(
            "Average_Order_Value",
            ascending=False
        )
        .reset_index()
    )

    city_summary.to_csv(
        report_dir / "02_city_order_value.csv",
        index=False
    )

    print("\n--- AVERAGE ORDER VALUE BY CITY ---")
    print(city_summary.to_string(index=False))

    plt.figure(figsize=(11, 6))

    ax = sns.barplot(
        data=city_summary,
        x="Average_Order_Value",
        y="City",
        color="#FC8019"
    )

    ax.bar_label(ax.containers[0], fmt="%.2f", padding=3)

    plt.title("Average Order Value by City")
    plt.xlabel("Average Order Value")
    plt.margins(x=0.15)
    plt.tight_layout()

    plt.savefig(
        chart_dir / "04_city_order_value.png",
        dpi=300
    )

    plt.close()

    # 3. Average rating by food category

    category_summary = (
        delivered.groupby("Food_Category")
        .agg(
            Delivered_Orders=("Order_ID", "count"),
            Average_Rating=("Rating", "mean")
        )
        .round(3)
        .sort_values(
            "Average_Rating",
            ascending=False
        )
        .reset_index()
    )

    category_summary.to_csv(
        report_dir / "03_category_ratings.csv",
        index=False
    )

    print("\n--- AVERAGE RATING BY FOOD CATEGORY ---")
    print(category_summary.to_string(index=False))

    plt.figure(figsize=(11, 6))

    ax = sns.barplot(
        data=category_summary,
        x="Average_Rating",
        y="Food_Category",
        color="#FC8019"
    )

    ax.bar_label(ax.containers[0], fmt="%.3f", padding=3)

    plt.xlim(0, 5)
    plt.title("Average Rating by Food Category")
    plt.xlabel("Average Rating")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "05_category_ratings.png",
        dpi=300
    )

    plt.close()

    # 4. Correlation matrix

    numerical_columns = [
        "Order_Value",
        "Delivery_Time",
        "Rating",
        "Distance_km",
        "Discount",
        "Delivery_Fee"
    ]

    correlation_matrix = (
        delivered[numerical_columns]
        .corr()
        .round(4)
    )

    correlation_matrix.to_csv(
        report_dir / "04_correlation_matrix.csv"
    )

    print("\n--- CORRELATION MATRIX ---")
    print(correlation_matrix)

    plt.figure(figsize=(11, 8))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        vmin=-1,
        vmax=1,
        linewidths=0.5,
        square=True
    )

    plt.title("Numerical Variable Correlation Matrix")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "06_correlation_heatmap.png",
        dpi=300
    )

    plt.close()

    print("\nOBJECTIVE 2 COMPLETED")
    print("Charts saved:", chart_dir)
    print("Reports saved:", report_dir)