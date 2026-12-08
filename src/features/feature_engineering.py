
import pandas as pd


def create_engagement_status(df: pd.DataFrame) -> pd.DataFrame:
    """
    Classify customers as Active or Inactive.
    """

    df = df.copy()

    df["EngagementStatus"] = df["IsActiveMember"].map({
        1: "Active",
        0: "Inactive"
    })

    return df


def create_product_depth(df: pd.DataFrame) -> pd.DataFrame:
    """
    Classify customers based on the number of products they hold.
    """

    df = df.copy()

    df["ProductDepth"] = df["NumOfProducts"].apply(
        lambda count: "Single Product" if count == 1
        else "Multi Product"
    )

    return df


def create_relationship_strength_score(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate a rule-based relationship strength score.

    +1 for active membership.
    +1 for holding exactly two products.

    Score range: 0 to 2.
    """

    df = df.copy()

    active_score = (df["IsActiveMember"] == 1).astype(int)

    product_score = (df["NumOfProducts"] == 2).astype(int)

    df["RelationshipStrengthScore"] = (
        active_score + product_score
    )

    return df


def get_high_balance_threshold(
    df: pd.DataFrame,
    quantile: float = 0.75
) -> float:
    """
    Calculate a balance threshold using positive balances only.
    """

    if not 0 < quantile < 1:
        raise ValueError("Quantile must be between 0 and 1.")

    positive_balances = df.loc[
        df["Balance"] > 0, "Balance"
    ]

    if positive_balances.empty:
        raise ValueError("No positive balances available.")

    return float(positive_balances.quantile(quantile))


def create_high_balance_flag(
    df: pd.DataFrame,
    quantile: float = 0.75
) -> pd.DataFrame:
    """
    Identify customers whose balance is at or above
    the selected positive-balance percentile threshold.
    """

    df = df.copy()

    threshold = get_high_balance_threshold(df, quantile)

    df["IsHighBalance"] = df["Balance"] >= threshold

    return df



def create_retention_segment(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Classify customers into mutually exclusive retention segments.
    Earlier conditions have higher priority.
    """

    df = df.copy()

    if "EngagementStatus" not in df.columns:
        df = create_engagement_status(df)

    if "IsHighBalance" not in df.columns:
        df = create_high_balance_flag(df)

    conditions = [
        (df["EngagementStatus"] == "Inactive") &
        (df["NumOfProducts"] == 1),

        (df["EngagementStatus"] == "Inactive") &
        (df["IsHighBalance"]),

        (df["EngagementStatus"] == "Active") &
        (df["NumOfProducts"] == 1),

        (df["EngagementStatus"] == "Active") &
        (df["NumOfProducts"] == 2)
    ]

    segment_names = [
        "Inactive - Single Product",
        "Inactive - High Balance",
        "Active - Single Product",
        "Active - Two Products"
    ]

    df["RetentionSegment"] = "Other Customers"

    for condition, segment_name in zip(
        conditions, segment_names
    ):
        unassigned = df["RetentionSegment"] == "Other Customers"
        df.loc[condition & unassigned, "RetentionSegment"] = segment_name

    return df


def create_customer_features(
    df: pd.DataFrame,
    high_balance_quantile: float = 0.75
) -> pd.DataFrame:
    """
    Generate all customer features required for retention analysis.
    """

    df = df.copy()

    df = create_engagement_status(df)

    df = create_product_depth(df)

    df = create_relationship_strength_score(df)

    df = create_high_balance_flag(
        df,
        quantile=high_balance_quantile
    )

    df = create_retention_segment(df)

    return df
