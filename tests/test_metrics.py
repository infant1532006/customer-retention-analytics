
import pandas as pd
import pytest

from src.features.feature_engineering import create_customer_features
from src.metrics.retention_metrics import (
    calculate_overall_churn_rate,
    calculate_engagement_retention_ratio,
    calculate_product_depth_index,
    calculate_high_balance_disengagement_rate,
    calculate_credit_card_retention_difference,
    calculate_relationship_strength_index,
    calculate_all_retention_metrics
)


@pytest.fixture
def sample_metrics_data():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002, 1003, 1004, 1005, 1006],
        "IsActiveMember": [1, 0, 1, 0, 1, 0],
        "NumOfProducts": [1, 1, 2, 2, 3, 3],
        "Balance": [10000, 20000, 30000, 40000, 50000, 60000],
        "HasCrCard": [1, 0, 1, 0, 1, 0],
        "Exited": [0, 1, 0, 1, 1, 1]
    })

    return create_customer_features(df)


def test_calculate_overall_churn_rate(sample_metrics_data):
    result = calculate_overall_churn_rate(sample_metrics_data)

    assert result == pytest.approx(4 / 6 * 100)


def test_overall_churn_rate_empty_data():
    empty_df = pd.DataFrame(columns=["Exited"])

    with pytest.raises(ValueError, match="empty data"):
        calculate_overall_churn_rate(empty_df)


def test_calculate_engagement_retention_ratio(sample_metrics_data):
    result = calculate_engagement_retention_ratio(
        sample_metrics_data
    )

    # Active churn = 1/3; inactive churn = 3/3.
    assert result == pytest.approx(3.0)


def test_engagement_retention_ratio_zero_active_churn():
    df = pd.DataFrame({
        "EngagementStatus": ["Active", "Active", "Inactive"],
        "Exited": [0, 0, 1]
    })

    with pytest.raises(ValueError, match="Active customer churn rate"):
        calculate_engagement_retention_ratio(df)


def test_calculate_product_depth_index(sample_metrics_data):
    result = calculate_product_depth_index(sample_metrics_data)

    assert result == pytest.approx(2.0)


def test_product_depth_index_empty_data():
    empty_df = pd.DataFrame(columns=["NumOfProducts"])

    with pytest.raises(ValueError, match="empty data"):
        calculate_product_depth_index(empty_df)


def test_calculate_high_balance_disengagement_rate(sample_metrics_data):
    result = calculate_high_balance_disengagement_rate(
        sample_metrics_data
    )

    # The two highest positive balances belong to one inactive
    # and one active customer.
    assert result == pytest.approx(50.0)


def test_high_balance_disengagement_without_high_balance_customers():
    df = pd.DataFrame({
        "IsHighBalance": [False, False],
        "EngagementStatus": ["Active", "Inactive"]
    })

    with pytest.raises(ValueError, match="No high-balance customers"):
        calculate_high_balance_disengagement_rate(df)


def test_calculate_credit_card_retention_difference(sample_metrics_data):
    result = calculate_credit_card_retention_difference(
        sample_metrics_data
    )

    # Card holders: 2/3 retained = 66.67%.
    # Non-holders: 0/3 retained = 0%.
    assert result == pytest.approx(200 / 3)


def test_credit_card_retention_difference_missing_group():
    df = pd.DataFrame({
        "HasCrCard": [1, 1],
        "Exited": [0, 1]
    })

    with pytest.raises(ValueError, match="Both credit card ownership groups"):
        calculate_credit_card_retention_difference(df)


def test_calculate_relationship_strength_index(sample_metrics_data):
    result = calculate_relationship_strength_index(
        sample_metrics_data
    )

    assert result == pytest.approx(5 / 6)

def test_relationship_strength_index_empty_data():
    empty_df = pd.DataFrame(
        columns=["RelationshipStrengthScore"]
    )

    with pytest.raises(ValueError, match="empty data"):
        calculate_relationship_strength_index(empty_df)


def test_calculate_all_retention_metrics(sample_metrics_data):
    result = calculate_all_retention_metrics(sample_metrics_data)

    assert len(result) == 6

    assert result["Overall Churn Rate (%)"] == pytest.approx(4 / 6 * 100)
    assert result["Engagement Retention Ratio"] == pytest.approx(3.0)
    assert result["Product Depth Index"] == pytest.approx(2.0)
    assert result["High-Balance Disengagement Rate (%)"] == pytest.approx(50.0)
    assert result["Credit Card Retention Difference (pp)"] == pytest.approx(200 / 3)
    assert result["Relationship Strength Index"] == pytest.approx(5 / 6)

