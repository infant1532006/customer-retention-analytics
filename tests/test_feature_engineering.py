
import pandas as pd
import pytest

from src.features.feature_engineering import (
    create_engagement_status,
    create_product_depth,
    create_relationship_strength_score,
    get_high_balance_threshold,
    create_high_balance_flag,
    create_retention_segment,
    create_customer_features
)


@pytest.fixture
def sample_customer_data():
    return pd.DataFrame({
        "CustomerId": [1001, 1002, 1003, 1004, 1005],
        "IsActiveMember": [1, 0, 1, 0, 1],
        "NumOfProducts": [1, 1, 2, 2, 3],
        "Balance": [10000, 20000, 30000, 40000, 50000],
        "CreditScore": [650, 700, 720, 680, 750],
        "Age": [30, 40, 35, 45, 28],
        "Tenure": [5, 8, 3, 6, 2],
        "HasCrCard": [1, 0, 1, 1, 0],
        "EstimatedSalary": [60000, 70000, 80000, 90000, 50000],
        "Exited": [0, 1, 0, 1, 0],
        "Geography": ["France", "Germany", "Spain", "France", "Germany"],
        "Gender": ["Male", "Female", "Male", "Female", "Male"]
    })


def test_create_engagement_status(sample_customer_data):
    result = create_engagement_status(sample_customer_data)

    assert result["EngagementStatus"].tolist() == [
        "Active", "Inactive", "Active", "Inactive", "Active"
    ]


def test_create_product_depth(sample_customer_data):
    result = create_product_depth(sample_customer_data)

    assert result["ProductDepth"].tolist() == [
        "Single Product",
        "Single Product",
        "Multi Product",
        "Multi Product",
        "Multi Product"
    ]


def test_create_relationship_strength_score(sample_customer_data):
    result = create_relationship_strength_score(sample_customer_data)

    assert result["RelationshipStrengthScore"].tolist() == [
        1, 0, 2, 1, 1
    ]


def test_get_high_balance_threshold(sample_customer_data):
    threshold = get_high_balance_threshold(sample_customer_data)

    assert threshold == pytest.approx(40000)


def test_create_high_balance_flag(sample_customer_data):
    result = create_high_balance_flag(sample_customer_data)

    assert result["IsHighBalance"].tolist() == [
        False, False, False, True, True
    ]


def test_create_retention_segment_priority(sample_customer_data):
    result = create_retention_segment(sample_customer_data)

    assert result["RetentionSegment"].tolist() == [
        "Active - Single Product",
        "Inactive - Single Product",
        "Active - Two Products",
        "Inactive - High Balance",
        "Other Customers"
    ]


def test_create_customer_features(sample_customer_data):
    result = create_customer_features(sample_customer_data)

    expected_columns = [
        "EngagementStatus",
        "ProductDepth",
        "RelationshipStrengthScore",
        "IsHighBalance",
        "RetentionSegment"
    ]

    for column in expected_columns:
        assert column in result.columns

    assert len(result) == len(sample_customer_data)
    assert result["RetentionSegment"].notna().all()
