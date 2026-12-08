
import pandas as pd


def calculate_product_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate customer count and percentage for each product count.
    """

    summary = (
        df.groupby("NumOfProducts")
        .agg(TotalCustomers=("CustomerId", "count"))
        .reset_index()
        .sort_values("NumOfProducts")
    )

    summary["CustomerPercentage"] = (
        summary["TotalCustomers"] / len(df) * 100
    )

    return summary


def calculate_product_churn_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate customer count, churn count, churn rate,
    and retention rate for each product count.
    """

    summary = (
        df.groupby("NumOfProducts")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values("NumOfProducts")
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary


def calculate_single_vs_multi_product_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Compare customers holding one product with those holding
    more than one product.
    """

    df = df.copy()

    df["ProductGroup"] = df["NumOfProducts"].apply(
        lambda count: "Single Product" if count == 1
        else "Multi Product"
    )

    summary = (
        df.groupby("ProductGroup")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary


def calculate_product_depth_index(df: pd.DataFrame) -> float:
    """
    Calculate the average number of products held per customer.

    This measures product holdings, not actual product usage.
    """

    if df.empty:
        raise ValueError("Cannot calculate product depth for empty data.")

    return float(df["NumOfProducts"].sum() / len(df))


def calculate_product_engagement_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate churn metrics for each combination of product count
    and engagement status.
    """

    summary = (
        df.groupby(["NumOfProducts", "EngagementStatus"])
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values(["NumOfProducts", "EngagementStatus"])
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary


def calculate_churn_contribution_by_product(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate each product-count group's share of all churned customers.
    """

    summary = (
        df.groupby("NumOfProducts")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values("NumOfProducts")
    )

    total_churned = summary["ChurnedCustomers"].sum()

    if total_churned == 0:
        summary["ChurnContribution"] = 0.0
    else:
        summary["ChurnContribution"] = (
            summary["ChurnedCustomers"] / total_churned * 100
        )

    return summary
