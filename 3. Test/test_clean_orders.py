import pandas as pd
from cleaning import clean_orders_data   # change filename
import warnings
warnings.simplefilter(action="ignore", category=UserWarning)

def test_remove_nulls():
    df = pd.DataFrame({
        "product_name": ["Laptop", None],
        "category": ["Electronics", None],
        "status": ["Delivered", None],
        "shipping_country": ["India", None],
        "quantity": [5, 3]
    })

    cleaned = clean_orders_data(df)

    assert cleaned.isnull().sum().sum() == 0


def test_remove_duplicates():
    df = pd.DataFrame({
        "product_name": ["Laptop", "Laptop"],
        "category": ["Electronics", "Electronics"],
        "status": ["Delivered", "Delivered"],
        "shipping_country": ["India", "India"],
        "quantity": [5, 5]
    })

    cleaned = clean_orders_data(df)

    assert cleaned.duplicated().sum() == 0


def test_filter_invalid_quantity():
    df = pd.DataFrame({
        "product_name": ["Laptop", "Phone"],
        "category": ["Electronics", "Electronics"],
        "status": ["Delivered", "Delivered"],
        "shipping_country": ["India", "India"],
        "quantity": [5, -3]
    })

    cleaned = clean_orders_data(df)

    assert (cleaned["quantity"] <= 0).sum() == 0