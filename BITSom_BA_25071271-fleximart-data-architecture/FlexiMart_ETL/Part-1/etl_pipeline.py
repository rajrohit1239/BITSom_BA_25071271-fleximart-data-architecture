import pandas as pd
import mysql.connector
import re

# -----------------------------
# MySQL Connection
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="etl_user",
    password="etl123",
    database="fleximart"
)

cursor = conn.cursor()
print("Connected to MySQL successfully")

# -----------------------------
# Helper Functions
# -----------------------------
def clean_phone(phone):
    if pd.isna(phone):
        return None
    phone = re.sub(r"\D", "", str(phone))
    if phone.startswith("91") and len(phone) > 10:
        phone = phone[-10:]
    if phone.startswith("0"):
        phone = phone[1:]
    return phone

def parse_date(col):
    return pd.to_datetime(col, errors="coerce", dayfirst=True)

def fix_date(val):
    if pd.isna(val):
        return None
    return val.to_pydatetime()

# -----------------------------
# LOAD CSV FILES
# -----------------------------
customers = pd.read_csv("customers_raw.csv")
products = pd.read_csv("products_raw.csv")
sales = pd.read_csv("sales_raw.csv")

print("CSV files loaded")

# -----------------------------
# TRANSFORM: CUSTOMERS
# -----------------------------
customers = customers.drop_duplicates(subset="customer_id")

customers["email"] = customers["email"].fillna("unknown@email.com")
customers["phone"] = customers["phone"].apply(clean_phone)
customers["city"] = customers["city"].str.title().str.strip()
customers["registration_date"] = parse_date(customers["registration_date"])

# -----------------------------
# TRANSFORM: PRODUCTS
# -----------------------------
products["category"] = products["category"].str.title().str.strip()
products["product_name"] = products["product_name"].str.strip()

products["price"] = products["price"].fillna(products["price"].mean())
products["stock_quantity"] = products["stock_quantity"].fillna(0)

# -----------------------------
# TRANSFORM: SALES
# -----------------------------
sales = sales.drop_duplicates(subset="transaction_id")

sales = sales.dropna(subset=["customer_id", "product_id"])

sales["transaction_date"] = parse_date(sales["transaction_date"])

# -----------------------------
# TRUNCATE TABLES (ORDER MATTERS)
# -----------------------------
cursor.execute("SET FOREIGN_KEY_CHECKS=0")
cursor.execute("TRUNCATE TABLE sales")
cursor.execute("TRUNCATE TABLE customers")
cursor.execute("TRUNCATE TABLE products")
cursor.execute("SET FOREIGN_KEY_CHECKS=1")
conn.commit()

print("Tables truncated")

# -----------------------------
# LOAD: CUSTOMERS
# -----------------------------
customer_sql = """
INSERT INTO customers
(customer_id, first_name, last_name, email, phone, city, registration_date)
VALUES (%s,%s,%s,%s,%s,%s,%s)
"""

for _, r in customers.iterrows():
    cursor.execute(customer_sql, (
        r.customer_id,
        r.first_name.strip(),
        r.last_name.strip(),
        r.email.strip(),
        r.phone,
        r.city,
        fix_date(r.registration_date)
    ))

conn.commit()
print("Customers loaded")

# -----------------------------
# LOAD: PRODUCTS
# -----------------------------
product_sql = """
INSERT INTO products
(product_id, product_name, category, price, stock_quantity)
VALUES (%s,%s,%s,%s,%s)
"""

for _, r in products.iterrows():
    cursor.execute(product_sql, (
        r.product_id,
        r.product_name,
        r.category,
        float(r.price),
        int(r.stock_quantity)
    ))

conn.commit()
print("Products loaded")

# -----------------------------
# LOAD: SALES
# -----------------------------
sales_sql = """
INSERT INTO sales
(transaction_id, customer_id, product_id, quantity, unit_price, transaction_date, status)
VALUES (%s,%s,%s,%s,%s,%s,%s)
"""

for _, r in sales.iterrows():
    cursor.execute(sales_sql, (
        r.transaction_id,
        r.customer_id,
        r.product_id,
        int(r.quantity),
        float(r.unit_price),
        fix_date(r.transaction_date),
        r.status
    ))

conn.commit()
print("Sales loaded")

# -----------------------------
# CLOSE CONNECTION
# -----------------------------
cursor.close()
conn.close()

print("ETL pipeline finished successfully")
