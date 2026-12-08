
import pandas as pd


def calculate_overall_churn_rate(df: pd.DataFrame) -> float:
    """
    Calculate the percentage of customers who have churned.
    """

    if df.empty:
        raise ValueError("Cannot calculate churn rate for empty data.")

    return float(df["Exited"].mean() * 100)


def calculate_engagement_retention_ratio(
    df: pd.DataFrame
) -> float:
    """
    Compare inactive customer churn rate with active customer churn rate.

    A value of 1.88 means inactive customers have approximately
    1.88 times the churn rate of active customers.
    """

    churn_rates = (
        df.groupby("EngagementStatus")["Exited"].mean()
    )

    active_churn = churn_rates.get("Active", 0)
    inactive_churn = churn_rates.get("Inactive", 0)

    if active_churn == 0:
        raise ValueError(
            "Active customer churn rate cannot be zero."
        )

    return float(inactive_churn / active_churn)


def calculate_product_depth_index(df: pd.DataFrame) -> float:
    """
    Calculate the average number of products held per customer.

    This measures product holdings, not actual product usage.
    """

    if df.empty:
        raise ValueError(
            "Cannot calculate product depth for empty data."
        )

    return float(df["NumOfProducts"].mean())


def calculate_high_balance_disengagement_rate(
    df: pd.DataFrame
) -> float:
    """
    Calculate the percentage of high-balance customers
    who are inactive.
    """

    high_balance_customers = df[
        df["IsHighBalance"]
    ]

    if high_balance_customers.empty:
        raise ValueError(
            "No high-balance customers available."
        )

    inactive_high_balance = (
        high_balance_customers["EngagementStatus"] == "Inactive"
    ).sum()

    return float(
        inactive_high_balance /
        len(high_balance_customers) * 100
    )


def calculate_credit_card_retention_difference(
    df: pd.DataFrame
) -> float:
    """
    Calculate the difference in retention rates between
    credit card holders and non-holders.

    A positive value means card holders have a higher
    retention rate.
    """

    retention_rates = (
        df.groupby("HasCrCard")["Exited"]
        .apply(lambda exited: (1 - exited.mean()) * 100)
    )

    card_retention = retention_rates.get(1, None)
    no_card_retention = retention_rates.get(0, None)

    if card_retention is None or no_card_retention is None:
        raise ValueError(
            "Both credit card ownership groups must be present."
        )

    return float(card_retention - no_card_retention)


def calculate_relationship_strength_index(
    df: pd.DataFrame
) -> float:
    """
    Calculate the average relationship strength score
    across all customers.

    Score range: 0 to 2.
    """

    if df.empty:
        raise ValueError(
            "Cannot calculate relationship strength for empty data."
        )

    return float(df["RelationshipStrengthScore"].mean())


def calculate_all_retention_metrics(
    df: pd.DataFrame
) -> dict:
    """
    Calculate all key retention KPIs and return them in one dictionary.
    """

    return {
        "Overall Churn Rate (%)":
            calculate_overall_churn_rate(df),

        "Engagement Retention Ratio":
            calculate_engagement_retention_ratio(df),

        "Product Depth Index":
            calculate_product_depth_index(df),

        "High-Balance Disengagement Rate (%)":
            calculate_high_balance_disengagement_rate(df),

        "Credit Card Retention Difference (pp)":
            calculate_credit_card_retention_difference(df),

        "Relationship Strength Index":
            calculate_relationship_strength_index(df)
    }
