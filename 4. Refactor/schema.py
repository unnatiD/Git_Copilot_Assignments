import pandas as pd
from config import REQUIRED_COLUMNS

def validate_schema(df: pd.DataFrame):
    """
    Validates required columns exist in dataset
    """

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing_cols:
        raise ValueError(f"Missing columns: {missing_cols}")

    print("Schema validation passed ✔")

    return True