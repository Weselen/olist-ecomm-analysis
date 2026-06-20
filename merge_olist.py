# merge_olist.py
# Purpose: Join the 5 Olist source CSVs into a single raw combined file
# Output: data/raw/olist_merged_raw.csv

import pandas as pd
from pathlib import Path

# --- File paths ---
DATA_DIR = Path("data/raw/")

orders_path      = DATA_DIR / "olist_orders_dataset.csv"
items_path       = DATA_DIR / "olist_order_items_dataset.csv"
products_path    = DATA_DIR / "olist_products_dataset.csv"
customers_path   = DATA_DIR / "olist_customers_dataset.csv"
payments_path    = DATA_DIR / "olist_order_payments_dataset.csv"

# --- Load raw CSVs ---

print("Loading CSVs...")

orders      = pd.read_csv(orders_path)
items       = pd.read_csv(items_path)
products    = pd.read_csv(products_path)
customers   = pd.read_csv(customers_path)
payments    = pd.read_csv(payments_path)

print(f"Orders:    {orders.shape}")
print(f"Items:     {items.shape}")
print(f"Products:  {products.shape}")
print(f"Customers: {customers.shape}")
print(f"Payments:  {payments.shape}")

#--- Join Tables ---
print("\nJoining tables...")

df = items.merge(orders, on="order_id", how="left") 
print(f"After joining items and orders: {df.shape}")
df = df.merge(customers, on="customer_id", how="left")
print(f"After joining customers: {df.shape}")
df = df.merge(products, on="product_id", how="left")
print(f"After joining products: {df.shape}")

# Aggregate payments to one row per order before joining
payments_agg = payments.groupby("order_id").agg(
    total=("payment_value", "sum"),
    payment_installments=("payment_installments", "max"),
    payment_type=("payment_type", "first")
).reset_index()
df = df.merge(payments_agg, on="order_id", how="left")
print(f"After joining payments: {df.shape}")

#--- Save Merged CSV ---
output_path = Path("data/raw/olist_merged_raw.parquet")
df.to_parquet(output_path, index=False)
print(f"\nMerged data saved to: {output_path}")