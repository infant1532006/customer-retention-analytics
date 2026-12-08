
import pandas as pd


def calculate_engagement_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate customer count, churn count, churn rate,
    and retention rate by engagement status.
    """

    summary = (
        df.groupby("EngagementStatus")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum"),
            AverageBalance=("Balance", "mean")
        )
        .reset_index()
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary


def calculate_engagement_retention_ratio(
    summary: pd.DataFrame
) -> float:
    """
    Compare inactive customer churn rate with active customer churn rate.
    """

    churn_rates = summary.set_index("EngagementStatus")["ChurnRate"]

    active_churn = churn_rates.get("Active", 0)
    inactive_churn = churn_rates.get("Inactive", 0)

    if active_churn == 0:
        raise ValueError(
            "Active customer churn rate cannot be zero."
        )

    return float(inactive_churn / active_churn)


def calculate_single_product_engagement(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Analyze active and inactive customers holding one product.
    """

    single_product_df = df[
        df["NumOfProducts"] == 1
    ]

    summary = (
        single_product_df.groupby("EngagementStatus")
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


def calculate_inactive_high_balance_analysis(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Analyze churn among inactive high-balance customers.
    """

    inactive_high_balance = df[
        (df["EngagementStatus"] == "Inactive") &
        (df["IsHighBalance"])
    ]

    total_customers = len(inactive_high_balance)
    churned_customers = inactive_high_balance["Exited"].sum()

    churn_rate = (
        churned_customers / total_customers * 100
        if total_customers > 0 else 0
    )

    return pd.DataFrame({
        "TotalCustomers": [total_customers],
        "ChurnedCustomers": [churned_customers],
        "ChurnRate": [churn_rate],
        "RetentionRate": [100 - churn_rate]
    })


def calculate_engagement_segment_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate customer and churn metrics by engagement and product depth.
    """

    summary = (
        df.groupby(["EngagementStatus", "ProductDepth"])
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
