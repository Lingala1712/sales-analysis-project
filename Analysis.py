# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("superstore.csv")

# Display basic info
print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns)

# Data Cleaning
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# =========================
# ANALYSIS
# =========================

# 1. Total Sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# 2. Sales by Region
sales_by_region = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n", sales_by_region)

# 3. Top 10 Customers
top_customers = df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10)
print("\nTop Customers:\n", top_customers)

# 4. Monthly Sales Trend
df['Month'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()

# =========================
# VISUALIZATION
# =========================

# Sales by Region
sales_by_region.plot(kind='bar', title='Sales by Region')
plt.xlabel('Region')
plt.ylabel('Sales')
plt.show()

# Monthly Sales Trend
monthly_sales.plot(kind='line', title='Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.show()

# Top Customers
top_customers.plot(kind='bar', title='Top 10 Customers')
plt.xlabel('Customer')
plt.ylabel('Sales')
plt.show()
