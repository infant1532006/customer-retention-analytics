
from pathlib import Path

import pandas as pd


def load_data(file_path: str | Path) -> pd.DataFrame:
    """
    Load the customer retention dataset from a CSV file.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path.resolve()}"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("The dataset is empty.")

    return df



def validate_columns(df: pd.DataFrame) -> None:
    """
    Check whether all required columns exist in the dataset.
    """

    required_columns = [
        "CustomerId",
        "CreditScore",
        "Geography",
        "Gender",
        "Age",
        "Tenure",
        "Balance",
        "NumOfProducts",
        "HasCrCard",
        "IsActiveMember",
        "EstimatedSalary",
        "Exited"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def validate_data_quality(df: pd.DataFrame) -> None:
    """
    Check for missing values and duplicate records.
    """

    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    if missing_values > 0:
        raise ValueError(
            f"Dataset contains {missing_values} missing values."
        )

    if duplicate_rows > 0:
        raise ValueError(
            f"Dataset contains {duplicate_rows} duplicate rows."
        )

def validate_customer_ids(df: pd.DataFrame) -> None:
    """
    Check whether every customer has a unique identifier.
    """

    if "CustomerId" not in df.columns:
        raise ValueError("CustomerId column is missing.")

    duplicate_ids = df["CustomerId"].duplicated().sum()

    if duplicate_ids > 0:
        raise ValueError(
            f"Dataset contains {duplicate_ids} duplicate CustomerIds."
        )

def validate_binary_columns(df: pd.DataFrame) -> None:
    """
    Ensure binary columns contain only 0 and 1.
    """

    binary_columns = [
        "HasCrCard",
        "IsActiveMember",
        "Exited"
    ]

    for column in binary_columns:
        invalid_values = set(df[column].dropna().unique()) - {0, 1}

        if invalid_values:
            raise ValueError(
                f"Invalid values in {column}: {invalid_values}"
            )
def validate_product_counts(df: pd.DataFrame) -> None:
    """
    Ensure product counts are positive whole numbers.
    """

    if "NumOfProducts" not in df.columns:
        raise ValueError("NumOfProducts column is missing.")

    if not pd.api.types.is_numeric_dtype(df["NumOfProducts"]):
        raise TypeError("NumOfProducts must contain numeric values.")

    invalid_values = df.loc[
        (df["NumOfProducts"] <= 0) |
        (df["NumOfProducts"] % 1 != 0),
        "NumOfProducts"
    ].unique()

    if len(invalid_values) > 0:
        raise ValueError(
            f"Invalid product counts: {invalid_values}"
        )
def validate_numeric_columns(df: pd.DataFrame) -> None:
    """
    Ensure required numerical columns contain numeric values.
    """

    numeric_columns = [
        "CreditScore",
        "Age",
        "Tenure",
        "Balance",
        "EstimatedSalary"
    ]

    for column in numeric_columns:
        if column not in df.columns:
            raise ValueError(f"{column} column is missing.")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise TypeError(
                f"{column} must contain numeric values."
            )

def validate_numeric_ranges(df: pd.DataFrame) -> None:
    """
    Ensure numerical columns contain values within valid ranges.
    """

    valid_ranges = {
        "CreditScore": (0, 850),
        "Age": (18, 120),
        "Tenure": (0, 10),
        "Balance": (0, float("inf")),
        "EstimatedSalary": (0, float("inf"))
    }

    for column, (minimum, maximum) in valid_ranges.items():
        invalid_values = df.loc[
            (df[column] < minimum) |
            (df[column] > maximum),
            column
        ]

        if not invalid_values.empty:
            raise ValueError(
                f"Invalid values in {column}: "
                f"{invalid_values.unique()}"
        )
def validate_dataset(df: pd.DataFrame) -> bool:
    """
    Run all dataset validation checks.
    """

    validate_columns(df)
    validate_data_quality(df)
    validate_customer_ids(df)
    validate_binary_columns(df)
    validate_product_counts(df)
    validate_numeric_columns(df)
    validate_numeric_ranges(df)

    return True

def load_and_validate_data(
    file_path: str | Path
) -> pd.DataFrame:
    """
    Load the dataset and validate it before returning.
    """

    df = load_data(file_path)

    validate_dataset(df)

    return df