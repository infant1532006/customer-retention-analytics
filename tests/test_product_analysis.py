
import pandas as pd
import pytest

from src.features.feature_engineering import create_customer_features
from src.analysis.product_analysis import (
    calculate_product_distribution,
    calculate_product_churn_summary,
    calculate_single_vs_multi_product_summary,
    calculate_product_depth_index,
    calculate_product_engagement_summary,
    calculate_churn_contribution_by_product
)


@pytest.fixture
def sample_product_data():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002, 1003, 1004, 1005, 1006],
        "IsActiveMember": [1, 0, 1, 0, 1, 0],
        "NumOfProducts": [1, 1, 2, 2, 3, 3],
        "Balance": [10000, 20000, 30000, 40000, 50000, 60000],
        "Exited": [0, 1, 0, 1, 1, 1]
    })

    return create_customer_features(df)


def test_calculate_product_distribution(sample_product_data):
    result = calculate_product_distribution(sample_product_data)

    assert result["TotalCustomers"].sum() == 6
    assert result["CustomerPercentage"].sum() == pytest.approx(100)

    one_product = result[
        result["NumOfProducts"] == 1
    ].iloc[0]

    assert one_product["TotalCustomers"] == 2


def test_calculate_product_churn_summary(sample_product_data):
    result = calculate_product_churn_summary(sample_product_data)

    assert result["TotalCustomers"].sum() == 6
    assert result["ChurnedCustomers"].sum() == 4

    two_products = result[
        result["NumOfProducts"] == 2
    ].iloc[0]

    assert two_products["TotalCustomers"] == 2
    assert two_products["ChurnedCustomers"] == 1
    assert two_products["ChurnRate"] == pytest.approx(50)


def test_calculate_single_vs_multi_product_summary(sample_product_data):
    result = calculate_single_vs_multi_product_summary(
        sample_product_data
    )

    assert result["TotalCustomers"].sum() == 6

    single = result[
        result["ProductGroup"] == "Single Product"
    ].iloc[0]

    multi = result[
        result["ProductGroup"] == "Multi Product"
    ].iloc[0]

    assert single["TotalCustomers"] == 2
    assert multi["TotalCustomers"] == 4

    assert single["ChurnRate"] == pytest.approx(50)
    assert multi["ChurnRate"] == pytest.approx(75)


def test_calculate_product_depth_index(sample_product_data):
    result = calculate_product_depth_index(sample_product_data)

    expected = 12 / 6

    assert result == pytest.approx(expected)


def test_calculate_product_depth_index_empty_data():
    empty_df = pd.DataFrame(columns=["CustomerId", "NumOfProducts"])

    with pytest.raises(ValueError, match="empty data"):
        calculate_product_depth_index(empty_df)


def test_calculate_product_engagement_summary(sample_product_data):
    result = calculate_product_engagement_summary(
        sample_product_data
    )

    assert result["TotalCustomers"].sum() == 6
    assert result["ChurnedCustomers"].sum() == 4
    assert result["ChurnRate"].between(0, 100).all()


def test_calculate_churn_contribution_by_product(sample_product_data):
    result = calculate_churn_contribution_by_product(
        sample_product_data
    )

    assert result["ChurnedCustomers"].sum() == 4
    assert result["ChurnContribution"].sum() == pytest.approx(100)


def test_churn_contribution_with_no_churned_customers():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "NumOfProducts": [1, 2],
        "Exited": [0, 0]
    })

    result = calculate_churn_contribution_by_product(df)

    assert result["ChurnedCustomers"].sum() == 0
    assert result["ChurnContribution"].sum() == 0
