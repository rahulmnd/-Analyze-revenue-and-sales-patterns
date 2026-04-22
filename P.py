import pandas as pd
import matplotlib.pyplot as plt

# Load dataset (make sure file name is correct)
df = pd.read_csv("online_retail.csv", encoding='ISO-8859-1')

# Remove rows where important columns are missing
df = df.dropna(subset=['CustomerID', 'DescriptioN'])

# Remove negative or zero quantities
df = df[df['Quantity'] > 0]

# Create Revenue column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Convert date column safely
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Remove invalid dates
df = df.dropna(subset=['InvoiceDate'])

# -----------------------------
# Analysis
# -----------------------------

# Top products by revenue
top_products = df.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(10)
print(top_products)

# Top products by quantity
top_qty = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

# Sales by country
country_sales = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)

# Monthly sales
df['Month'] = df['InvoiceDate'].dt.strftime('%Y-%m')
monthly_sales = df.groupby('Month')['Revenue'].sum()

# -----------------------------
# Visualization
# -----------------------------

# Bar chart - Top products
top_products.plot(kind='bar', figsize=(10,5), color='skyblue')
plt.title("Top 10 Products by Revenue")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Line chart - Monthly trend
monthly_sales.plot(figsize=(10,5), marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()