import pandas as pd

from config.settings import REPORTS_DIR


def calculate_kpis(df):

    total_orders = df["Order_ID"].nunique()

    total_customers = df["Customer_ID"].nunique()

    delivered = df[df["Order_Status"] == "Delivered"]

    cancelled = df[df["Order_Status"] == "Cancelled"]

    returned = df[df["Order_Status"] == "Returned"]

    customer_frequency = df.groupby(
        "Customer_ID"
    )["Order_ID"].nunique()

    repeat_customers = (
        customer_frequency > 1
    ).sum()

    kpis = {

        "Total Orders": total_orders,

        "Total Customers": total_customers,

        "Total Cities": df["City"].nunique(),

        "Total Restaurants": df["Restaurant_Name"].nunique(),

        "Total Food Categories": df["Food_Category"].nunique(),

        "Total Order Value": df["Order_Value"].sum(),

        "Average Order Value": df["Order_Value"].mean(),

        "Median Order Value": df["Order_Value"].median(),

        "Delivered Order Value": delivered["Order_Value"].sum(),

        "Average Delivery Time": delivered["Delivery_Time"].mean(),

        "Average Customer Rating": delivered["Rating"].mean(),

        "Average Delivery Distance": delivered["Distance_km"].mean(),

        "Total Recorded Discount": df["Discount"].sum(),

        "Average Discount": df["Discount"].mean(),

        "Average Delivery Fee": df["Delivery_Fee"].mean(),

        "Delivered Orders": len(delivered),

        "Cancelled Orders": len(cancelled),

        "Returned Orders": len(returned),

        "Delivery Success Rate (%)": (
            len(delivered) / total_orders * 100
        ),

        "Cancellation Rate (%)": (
            len(cancelled) / total_orders * 100
        ),

        "Return Rate (%)": (
            len(returned) / total_orders * 100
        ),

        "Repeat Customers": repeat_customers,

        "Repeat Customer Rate (%)": (
            repeat_customers / total_customers * 100
        ),

        "Orders per Customer": (
            total_orders / total_customers
        ),

        "Discounted Order Rate (%)": (
            (df["Discount"] > 0).mean() * 100
        )
    }

    kpi_df = pd.DataFrame(
        list(kpis.items()),
        columns=["KPI", "Value"]
    )

    kpi_df["Value"] = kpi_df["Value"].round(2)

    REPORTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    kpi_df.to_csv(
        REPORTS_DIR / "kpi_summary.csv",
        index=False
    )

    print("\n========== KPI SUMMARY ==========")

    print(kpi_df.to_string(index=False))

    print("\nKPI report saved successfully!")

    return kpi_df