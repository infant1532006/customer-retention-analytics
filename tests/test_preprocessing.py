import pandas as pd

from src.data.preprocessing import validate_dataset


def test_validate_dataset_with_valid_data():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, 40],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    assert validate_dataset(df) is True

def test_validate_dataset_with_missing_column():
    df = pd.DataFrame({
        "CustomerId": [1001],
        "Age": [30]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for missing columns."

    except ValueError as error:
        assert "Missing required columns" in str(error)

def test_validate_dataset_with_duplicate_customer_ids():
    df = pd.DataFrame({
        "CustomerId": [1001, 1001],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, 40],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for duplicate customer IDs."

    except ValueError as error:
        assert "duplicate CustomerIds" in str(error)

def test_validate_dataset_with_invalid_binary_values():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, 40],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 2],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for invalid binary values."

    except ValueError as error:
        assert "Invalid values in HasCrCard" in str(error)

def test_validate_dataset_with_invalid_product_counts():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, 40],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 0],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for invalid product counts."

    except ValueError as error:
        assert "Invalid product counts" in str(error)

def test_validate_dataset_with_invalid_numeric_ranges():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, -5],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for invalid numerical ranges."

    except ValueError as error:
        assert "Invalid values in Age" in str(error)

def test_validate_dataset_with_invalid_numeric_types():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, "forty"],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, 80000],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected TypeError for invalid numeric data."

    except TypeError as error:
        assert "Age must contain numeric values" in str(error)

def test_validate_dataset_with_missing_values():
    df = pd.DataFrame({
        "CustomerId": [1001, 1002],
        "CreditScore": [650, 720],
        "Geography": ["France", "Germany"],
        "Gender": ["Male", "Female"],
        "Age": [30, 40],
        "Tenure": [5, 8],
        "Balance": [50000, 75000],
        "NumOfProducts": [1, 2],
        "HasCrCard": [1, 0],
        "IsActiveMember": [1, 0],
        "EstimatedSalary": [60000, None],
        "Exited": [0, 1]
    })

    try:
        validate_dataset(df)
        assert False, "Expected ValueError for missing values."

    except ValueError as error:
        assert "missing values" in str(error)