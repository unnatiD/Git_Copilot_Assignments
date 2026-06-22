def clean_orders_data(df):
    """
    Cleans the orders dataset by performing the following operations:

    1. Handles missing values in text columns by replacing them with 'Unknown'
    2. Removes duplicate rows
    3. Normalizes string casing for consistency
    4. Filters out invalid quantities (quantity <= 0)

    Parameters:
    df (pd.DataFrame): Raw orders dataset

    Returns:
    pd.DataFrame: Cleaned dataset
    """

    print("========== CLEANING STARTED ==========")

    print("\nOriginal Shape:", df.shape)

    # Handle null values
    text_cols = ["product_name", "category", "status", "shipping_country"]
    for col in text_cols:
        df[col] = df[col].fillna("Unknown")

    # Remove duplicates
    df = df.drop_duplicates()

    # Normalize string casing
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip().str.title()

    # Filter invalid quantities
    df = df[df["quantity"] > 0]

    print("\nFinal Shape:", df.shape)
    print("========== CLEANING COMPLETED ==========")

    return df