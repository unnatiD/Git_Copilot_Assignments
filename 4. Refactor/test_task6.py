import pandas as pd
from transform import transform_orders_with_products


def test_join_and_columns():
    orders = pd.DataFrame({
        "order_id": [1],
        "product_name": ["Laptop"],
        "quantity": [2],
        "order_date": ["2024-01-01"]
    })

    products = pd.DataFrame({
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "unit_price": [1000]
    })

    result = transform_orders_with_products(orders, products)

    assert "revenue" in result.columns
    assert "category" in result.columns


def test_revenue_calculation():
    orders = pd.DataFrame({
        "order_id": [1],
        "product_name": ["Laptop"],
        "quantity": [2],
        "order_date": ["2024-01-01"]
    })

    products = pd.DataFrame({
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "unit_price": [1000]
    })

    result = transform_orders_with_products(orders, products)

    assert result["revenue"].iloc[0] == 2000


def test_running_total():
    orders = pd.DataFrame({
        "order_id": [1, 2],
        "product_name": ["Laptop", "Laptop"],
        "quantity": [1, 1],
        "order_date": ["2024-01-01", "2024-01-02"]
    })

    products = pd.DataFrame({
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "unit_price": [1000]
    })

    result = transform_orders_with_products(orders, products)

    assert "running_total_revenue" in result.columns
    assert result["running_total_revenue"].iloc[-1] == 2000