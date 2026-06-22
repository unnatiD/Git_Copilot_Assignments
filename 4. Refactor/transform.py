import pandas as pd
from schema import validate_schema
from config import TEXT_COLUMNS


def transform_orders(df: pd.DataFrame):
    """
    Basic ETL transformation for orders dataset
    """

    print("=== ORDERS TRANSFORMATION STARTED ===")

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

    print("=== ORDERS TRANSFORMATION COMPLETED ===")

    return df


# =========================================================
# TASK 6 - ADVANCED ETL (JOIN + AGGREGATION + RUNNING TOTAL)
# =========================================================

def transform_orders_with_products(orders_df: pd.DataFrame,
                                   products_df: pd.DataFrame):
    """
    Advanced ETL:
    - Join orders with products
    - Create revenue
    - Category aggregation
    - Running total revenue
    """

    print("=== ADVANCED ETL STARTED ===")

    # Merge (JOIN)
    df = orders_df.merge(products_df, on="product_name", how="left")

    df = df.copy()

    # Revenue calculation
    df["revenue"] = df["quantity"] * df["unit_price"]

    print("Revenue calculated ✔")

    # Category aggregation
    category_summary = (
        df.groupby("category")["revenue"]
        .sum()
        .reset_index()
        .rename(columns={"revenue": "category_revenue"})
    )

    df = df.merge(category_summary, on="category", how="left")

    print("Category aggregation done ✔")

    # Running total (sorted by date)
    df = df.sort_values(["order_date", "order_id"])
    df["running_total_revenue"] = df["revenue"].cumsum()

    print("Running total calculated ✔")

    print("=== ADVANCED ETL COMPLETED ===")

    return df


# Optional run block
if __name__ == "__main__":

    orders = pd.read_csv("orders_sample.csv")
    products = pd.read_csv("products.csv")

    cleaned_orders = transform_orders(orders)

    final_df = transform_orders_with_products(cleaned_orders, products)

    final_df.to_csv("orders_final.csv", index=False)

    print("Saved: orders_final.csv ✔")