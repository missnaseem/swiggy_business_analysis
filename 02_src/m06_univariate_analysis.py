import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from config.settings import CHARTS_DIR, REPORTS_DIR


def univariate_analysis(df):

    chart_dir = CHARTS_DIR / "01_Univariate"
    report_dir = REPORTS_DIR / "01_Univariate"

    chart_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    print("\n========== OBJECTIVE 1 ==========")
    print("UNIVARIATE ANALYSIS")

    # 1. Order value distribution

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=df,
        x="Order_Value",
        bins=30,
        kde=True,
        color="#FC8019"
    )

    plt.axvline(
        df["Order_Value"].mean(),
        color="#263238",
        linestyle="--",
        label="Mean"
    )

    plt.axvline(
        df["Order_Value"].median(),
        color="#00897B",
        linestyle="--",
        label="Median"
    )

    plt.title("Distribution of Order Value")
    plt.xlabel("Order Value")
    plt.ylabel("Number of Orders")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        chart_dir / "01_order_value_distribution.png",
        dpi=300
    )

    plt.close()

    # 2. Categorical analysis

    categorical_columns = {
        "Food_Category": "Food Category",
        "Restaurant_Name": "Restaurant",
        "City": "City",
        "Payment_Method": "Payment Method",
        "Order_Status": "Order Status"
    }

    for number, (column, title) in enumerate(
        categorical_columns.items(),
        start=2
    ):

        summary = (
            df[column]
            .value_counts()
            .reset_index()
        )

        summary.columns = [column, "Total_Orders"]

        summary["Order_Share_Percentage"] = (
            summary["Total_Orders"] / len(df) * 100
        ).round(2)

        summary.to_csv(
            report_dir / f"{number:02d}_{column.lower()}.csv",
            index=False
        )

        print(f"\n--- ORDERS BY {title.upper()} ---")
        print(summary.head(10).to_string(index=False))

        plot_data = summary.head(10)

        plt.figure(figsize=(11, 6))

        ax = sns.barplot(
            data=plot_data,
            x="Total_Orders",
            y=column,
            color="#FC8019"
        )

        ax.bar_label(ax.containers[0], padding=3)

        plt.title(f"Order Volume by {title}")
        plt.xlabel("Total Orders")
        plt.ylabel(title)
        plt.margins(x=0.15)
        plt.tight_layout()

        plt.savefig(
            chart_dir / f"{number:02d}_{column.lower()}.png",
            dpi=300
        )

        plt.close()

    # 3. Customer rating distribution

    delivered = df[df["Order_Status"] == "Delivered"]

    rating_summary = (
        delivered["Rating_Category"]
        .value_counts(sort=False)
        .reset_index()
    )

    rating_summary.columns = [
        "Rating_Category",
        "Total_Orders"
    ]

    rating_summary["Percentage"] = (
        rating_summary["Total_Orders"]
        / len(delivered) * 100
    ).round(2)

    rating_summary.to_csv(
        report_dir / "07_rating_summary.csv",
        index=False
    )

    plt.figure(figsize=(10, 6))

    sns.histplot(
        data=delivered,
        x="Rating",
        bins=20,
        color="#FC8019"
    )

    plt.title("Customer Rating Distribution")
    plt.xlabel("Rating")
    plt.ylabel("Delivered Orders")
    plt.tight_layout()

    plt.savefig(
        chart_dir / "07_rating_distribution.png",
        dpi=300
    )

    plt.close()

    print("\n--- CUSTOMER RATING SUMMARY ---")
    print(rating_summary.to_string(index=False))

    # 4. Numerical statistics

    numerical_columns = [
        "Order_Value",
        "Delivery_Time",
        "Rating",
        "Distance_km",
        "Discount",
        "Delivery_Fee"
    ]

    df[numerical_columns].describe().T.round(2).to_csv(
        report_dir / "08_numerical_statistics.csv"
    )

    print("\nOBJECTIVE 1 COMPLETED")
    print("Charts saved:", chart_dir)
    print("Reports saved:", report_dir)