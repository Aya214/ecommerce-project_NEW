import pandas as pd
from sqlalchemy import create_engine

# الاتصال بقاعدة البيانات

engine = create_engine(
    "postgresql://postgres:1234@localhost:5432/postgres"
)

# =========================
# CUSTOMERS
# =========================

customers_df = pd.read_csv("data/customers.csv")

customers_df.to_sql(
    "customers",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("customers loaded")

# =========================
# PRODUCTS
# =========================

products_df = pd.read_csv("data/products.csv")

products_df.to_sql(
    "products",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("products loaded")

# =========================
# ORDERS
# =========================

orders_df = pd.read_csv("data/orders.csv")

orders_df.to_sql(
    "orders",
    engine,
    schema="raw",
    if_exists="replace",
    index=False
)

print("orders loaded")

print("All data loaded successfully")