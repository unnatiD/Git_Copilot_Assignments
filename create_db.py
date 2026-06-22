import pandas as pd
import sqlite3

orders = pd.read_csv("orders_sample.csv")
products = pd.read_csv("products.csv")

conn = sqlite3.connect("etl.db")

# MUST include BOTH tables
orders.to_sql("orders", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)

conn.commit()
conn.close()

print("DB created successfully ✔")