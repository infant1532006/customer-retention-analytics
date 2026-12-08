
import pandas as pd
import pytest

from src.features.feature_engineering import create_customer_features
from src.analysis.engagement_analysis import (
    calculate_engagement_summary,
    calculate_engagement_retention_ratio,
    calculate_single_product_engagement,
    calculate_inactive_high_balance_analysis,
    calculate_engagement_segment_summary
)


@pytest.fixture
def sample_engagement_data():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002, 1003, 1004],
        "IsActiveMember": [1, 0, 1, 0],
        "NumOfProducts": [1, 1, 2, 2],
        "Balance": [10000, 20000, 30000, 50000],
        "Exited": [0, 1, 0, 1]
    })

    return create_customer_features(df)


def test_calculate_engagement_summary(sample_engagement_data):
    result = calculate_engagement_summary(sample_engagement_data)

    assert len(result) == 2

    active = result[result["EngagementStatus"] == "Active"].iloc[0]
    inactive = result[result["EngagementStatus"] == "Inactive"].iloc[0]

    assert active["TotalCustomers"] == 2
    assert active["ChurnedCustomers"] == 0
    assert active["ChurnRate"] == pytest.approx(0)

    assert inactive["TotalCustomers"] == 2
    assert inactive["ChurnedCustomers"] == 2
    assert inactive["ChurnRate"] == pytest.approx(100)


def test_calculate_engagement_retention_ratio(sample_engagement_data):
    summary = calculate_engagement_summary(sample_engagement_data)

    with pytest.raises(ValueError, match="Active customer churn rate"):
        calculate_engagement_retention_ratio(summary)


def test_calculate_single_product_engagement(sample_engagement_data):
    result = calculate_single_product_engagement(sample_engagement_data)

    assert len(result) == 2

    active = result[result["EngagementStatus"] == "Active"].iloc[0]
    inactive = result[result["EngagementStatus"] == "Inactive"].iloc[0]

    assert active["TotalCustomers"] == 1
    assert inactive["TotalCustomers"] == 1

    assert active["ChurnRate"] == pytest.approx(0)
    assert inactive["ChurnRate"] == pytest.approx(100)


def test_calculate_inactive_high_balance_analysis(sample_engagement_data):
    result = calculate_inactive_high_balance_analysis(
        sample_engagement_data
    )

    assert result.loc[0, "TotalCustomers"] == 1
    assert result.loc[0, "ChurnedCustomers"] == 1
    assert result.loc[0, "ChurnRate"] == pytest.approx(100)
    assert result.loc[0, "RetentionRate"] == pytest.approx(0)


def test_calculate_engagement_segment_summary(sample_engagement_data):
    result = calculate_engagement_segment_summary(
        sample_engagement_data
    )

    assert len(result) == 4

    assert result["TotalCustomers"].sum() == 4
    assert result["ChurnedCustomers"].sum() == 2

    assert result["ChurnRate"].between(0, 100).all()
