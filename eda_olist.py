# eda_olist.py
# Purpose: Exploratory Data Analysis on cleaned Olist dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# --- Load Cleaned Data ---
df = pd.read_parquet("data/cleaned/olist_cleaned.parquet")

# --- Convert date columns ---
date_columns = ['order_date', 'delivery_date', 'estimated_delivery_date',
                'shipping_limit_date', 'order_approved_at',
                'order_delivered_carrier_date']

print("Shape:", df.shape)
print("\nData Types:\n", df.dtypes)
print("\nColumns:", df.columns.tolist())
print("\nSample:\n", df.head())

# --- Extract time components ---
df['year'] = df['order_date'].dt.year
df['month'] = df['order_date'].dt.month
df['year_month'] = df['order_date'].dt.to_period('M')

print("Date range:", df['order_date'].min(), "to", df['order_date'].max())
print("Years in data:", sorted(df['order_date'].dt.year.dropna().unique()))

# --- Analysis: Monthly Revenue Trend ---
monthly_revenue = df.groupby('year_month')['total'].sum().reset_index()
monthly_revenue.columns = ['year_month', 'revenue']
monthly_revenue['year_month'] = monthly_revenue['year_month'].astype(str)
print(monthly_revenue)

# --- Analysis: Top 10 Products by Revenue ---
top_products = df.groupby('category')['total'].sum().reset_index().sort_values(by='total', ascending=False).head(10).reset_index(drop=True)
top_products.columns = ['category', 'revenue']
print(top_products)

# --- Analysis: Revenue by State ---
revenue_by_state = df.groupby('state')['total'].sum().reset_index().sort_values(by='total', ascending=False).reset_index(drop=True)
revenue_by_state.columns = ['state', 'revenue']
revenue_by_state['state'] = revenue_by_state['state'].str.upper()
print(revenue_by_state)

# --- Order Status Breakdown ---
print(df['status'].value_counts())

# --- Analysis: Average Order by Month ---
avg_order_by_month = df.groupby('year_month')['total'].mean().reset_index()
avg_order_by_month.columns = ['year_month', 'avg_order_value']
avg_order_by_month['year_month'] = avg_order_by_month['year_month'].astype(str)
print(avg_order_by_month)

# --- Analysis: Average Orders by Month --- 
orders_by_month = df.groupby('year_month')['order_id'].nunique().reset_index()
orders_by_month.columns = ['year_month', 'num_orders']
orders_by_month['year_month'] = orders_by_month['year_month'].astype(str)
print(orders_by_month)

# --- Charts ---

# --- Chart Styling ---
plt.style.use('seaborn-v0_8')
colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#3B1F2B']

# --- Monthly Revenue Trend ---
plt.figure(figsize=(12, 6))

plt.plot(monthly_revenue['year_month'], monthly_revenue['revenue'], marker='o', color=colors[0])
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Revenue (in BRL)', fontsize=12)

plt.xticks(rotation=45)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.savefig('data/charts/monthly_revenue_trend.png')
plt.show()

# --- Top 10 Categories by Revenue ---
top_sorted = top_products.sort_values('revenue', ascending=True)

plt.figure(figsize=(10, 6))
plt.barh(top_sorted['category'], top_sorted['revenue'], color=colors[1])
plt.title('Top 10 Categories by Revenue', fontsize=14, fontweight='bold', pad=15)
plt.ylabel('Category', fontsize=12)
plt.xlabel('Revenue (in BRL)', fontsize=12)
plt.xticks(rotation=45)
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'R${x/1e6:.1f}M'))
plt.tight_layout()
plt.savefig('data/charts/top_10_categories.png')
plt.show()

# --- Revenue by State ---
state_sorted = revenue_by_state.sort_values('revenue', ascending=True)

plt.figure(figsize=(10, 12))
plt.barh(state_sorted['state'], state_sorted['revenue'], color=colors[2])
plt.title('Revenue by State', fontsize=14, fontweight='bold', pad=15)
plt.ylabel('State', fontsize=12)
plt.xlabel('Revenue (in BRL)', fontsize=12)
plt.xticks(rotation=45)
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'R${x/1e6:.1f}M'))
plt.tight_layout()
plt.savefig('data/charts/revenue_by_state.png')
plt.show()

# --- Order Volume by Month ---
plt.figure(figsize=(12, 6))
plt.bar(orders_by_month['year_month'], orders_by_month['num_orders'], color=colors[4])
plt.title('Order Volume by Month', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Number of Orders', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('data/charts/order_volume_by_month.png')
plt.show()


# --- Average Order Value by Month ---
plt.figure(figsize=(12, 6))
plt.plot(avg_order_by_month['year_month'], avg_order_by_month['avg_order_value'], marker='o', color=colors[3])
plt.title('Average Order Value by Month', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Average Order Value (in BRL)', fontsize=12)
plt.xticks(rotation=45)
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.savefig('data/charts/avg_order_value_by_month.png')
plt.show()