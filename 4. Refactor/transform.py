import pandas as pd
from schema import validate_schema
from config import TEXT_COLUMNS


def transform_orders(df: pd.DataFrame):
    """
    ETL transformation for orders dataset
    """

    print("=== TRANSFORMATION STARTED ===")

    # Validate schema
    validate_schema(df)

    # Remove duplicates
    df = df.drop_duplicates().copy()
    print("Duplicates removed ✔")

    # Handle nulls
    for col in TEXT_COLUMNS:
        df[col] = df[col].fillna("Unknown")

    print("Null values handled ✔")

    # Normalize strings
    for col in TEXT_COLUMNS:
        df[col] = df[col].astype(str).str.strip().str.title()

    print("String normalization done ✔")

    # Filter invalid quantities
    df = df[df["quantity"] > 0].copy()
    print("Invalid quantities removed ✔")

    print("=== TRANSFORMATION COMPLETED ===")
    print("Final Shape:", df.shape)

    return df


# Optional run block
if __name__ == "__main__":
    df = pd.read_csv("orders_sample.csv")
    cleaned_df = transform_orders(df)
    cleaned_df.to_csv("orders_cleaned.csv", index=False)