from faker import Faker
import pandas as pd
import random

fake = Faker()

# =========================
# CUSTOMERS
# =========================

customers = []

for i in range(1, 501):

    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "country": fake.country()
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv("data/customers.csv", index=False)

# =========================
# PRODUCTS
# =========================

products = []

categories = [
    "Electronics",
    "Fashion",
    "Home",
    "Sports",
    "Beauty"
]

for i in range(1, 101):

    products.append({
        "product_id": i,
        "product_name": fake.word(),
        "category": random.choice(categories),
        "price": round(random.uniform(10, 1000), 2)
    })

products_df = pd.DataFrame(products)

products_df.to_csv("data/products.csv", index=False)

# =========================
# ORDERS
# =========================

orders = []

for i in range(1, 1001):

    quantity = random.randint(1, 5)

    price = round(random.uniform(20, 500), 2)

    orders.append({
        "order_id": i,
        "customer_id": random.randint(1, 500),
        "product_id": random.randint(1, 100),
        "quantity": quantity,
        "total_amount": round(quantity * price, 2),
        "order_date": fake.date_this_year()
    })

orders_df = pd.DataFrame(orders)

orders_df.to_csv("data/orders.csv", index=False)

print("All data generated successfully")