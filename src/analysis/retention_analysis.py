
import pandas as pd


def calculate_customer_retention_profile(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Compare customer characteristics between retained and churned groups.
    """

    summary = (
        df.groupby("Exited")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            AverageAge=("Age", "mean"),
            AverageBalance=("Balance", "mean"),
            AverageSalary=("EstimatedSalary", "mean"),
            AverageTenure=("Tenure", "mean"),
            AverageProducts=("NumOfProducts", "mean"),
            ActiveCustomerPercentage=("IsActiveMember", "mean")
        )
        .reset_index()
    )

    summary["CustomerStatus"] = summary["Exited"].map({
        0: "Retained",
        1: "Churned"
    })

    summary["ActiveCustomerPercentage"] *= 100

    return summary.drop(columns=["Exited"])


def calculate_relationship_strength_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate customer count, churn rate, and retention rate
    for each relationship strength score.
    """

    summary = (
        df.groupby("RelationshipStrengthScore")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values("RelationshipStrengthScore")
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary


def calculate_credit_card_retention_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Compare churn and retention between customers with and without
    a credit card.
    """

    summary = (
        df.groupby("HasCrCard")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values("HasCrCard")
    )

    summary["CardOwnership"] = summary["HasCrCard"].map({
        0: "No Credit Card",
        1: "Has Credit Card"
    })

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary.drop(columns=["HasCrCard"])


def calculate_retention_segment_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate customer count, churn rate, and retention rate
    for each retention segment.
    """

    summary = (
        df.groupby("RetentionSegment")
        .agg(
            TotalCustomers=("CustomerId", "count"),
            ChurnedCustomers=("Exited", "sum")
        )
        .reset_index()
        .sort_values("RetentionSegment")
    )

    summary["ChurnRate"] = (
        summary["ChurnedCustomers"] /
        summary["TotalCustomers"] * 100
    )

    summary["RetentionRate"] = 100 - summary["ChurnRate"]

    return summary
