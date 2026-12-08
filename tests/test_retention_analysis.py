
import pandas as pd
import pytest

from src.features.feature_engineering import create_customer_features
from src.analysis.retention_analysis import (
    calculate_customer_retention_profile,
    calculate_relationship_strength_summary,
    calculate_credit_card_retention_summary,
    calculate_retention_segment_summary
)


@pytest.fixture
def sample_retention_data():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002, 1003, 1004, 1005, 1006],
        "IsActiveMember": [1, 0, 1, 0, 1, 0],
        "NumOfProducts": [1, 1, 2, 2, 3, 3],
        "Balance": [10000, 20000, 30000, 40000, 50000, 60000],
        "Age": [25, 45, 35, 50, 40, 60],
        "EstimatedSalary": [30000, 40000, 50000, 60000, 70000, 80000],
        "Tenure": [2, 5, 3, 7, 4, 8],
        "HasCrCard": [1, 0, 1, 0, 1, 0],
        "Exited": [0, 1, 0, 1, 1, 1]
    })

    return create_customer_features(df)


def test_calculate_customer_retention_profile(sample_retention_data):
    result = calculate_customer_retention_profile(
        sample_retention_data
    )

    assert len(result) == 2
    assert result["TotalCustomers"].sum() == 6

    retained = result[
        result["CustomerStatus"] == "Retained"
    ].iloc[0]

    churned = result[
        result["CustomerStatus"] == "Churned"
    ].iloc[0]

    assert retained["TotalCustomers"] == 2
    assert churned["TotalCustomers"] == 4

    assert retained["AverageAge"] == pytest.approx(30)
    assert churned["AverageAge"] == pytest.approx(48.75)


def test_calculate_relationship_strength_summary(sample_retention_data):
    result = calculate_relationship_strength_summary(
        sample_retention_data
    )

    assert result["TotalCustomers"].sum() == 6
    assert result["ChurnedCustomers"].sum() == 4

    assert result["ChurnRate"].between(0, 100).all()
    assert result["RetentionRate"].between(0, 100).all()

    score_zero = result[
        result["RelationshipStrengthScore"] == 0
    ].iloc[0]

    assert score_zero["TotalCustomers"] == 2
    assert score_zero["ChurnedCustomers"] == 2
    assert score_zero["ChurnRate"] == pytest.approx(100)


def test_calculate_credit_card_retention_summary(sample_retention_data):
    result = calculate_credit_card_retention_summary(
        sample_retention_data
    )

    assert result["TotalCustomers"].sum() == 6

    no_card = result[
        result["CardOwnership"] == "No Credit Card"
    ].iloc[0]

    has_card = result[
        result["CardOwnership"] == "Has Credit Card"
    ].iloc[0]

    assert no_card["TotalCustomers"] == 3
    assert has_card["TotalCustomers"] == 3

    assert no_card["ChurnedCustomers"] == 3
    assert has_card["ChurnedCustomers"] == 1


def test_calculate_retention_segment_summary(sample_retention_data):
    result = calculate_retention_segment_summary(
        sample_retention_data
    )

    assert result["TotalCustomers"].sum() == 6
    assert result["ChurnedCustomers"].sum() == 4

    assert result["ChurnRate"].between(0, 100).all()
    assert result["RetentionRate"].between(0, 100).all()

    assert result["RetentionSegment"].nunique() == 5
