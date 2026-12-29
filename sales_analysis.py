
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PROJECT SETUP
# ==========================================

output_folder = Path("output")
output_folder.mkdir(exist_ok=True)

# ==========================================
# 2. LOAD SALES DATA
# ==========================================

df = pd.read_csv("data/sales.csv")

print("\n===== FIRST 5 ROWS =====")
print(df.head())

# ==========================================
# 3. DATASET EXPLORATION
# ==========================================

print("\n===== DATASET DIMENSIONS =====")
print(df.shape)

print("\n===== DATASET INFORMATION =====")
df.info()

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

# ==========================================
# 4. DATA QUALITY CHECKS
# ==========================================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

# Convert columns to the correct data types
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

numeric_columns = ["Quantity", "Unit Price", "Sales"]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Remove rows with missing essential information
df = df.dropna(
    subset=[
        "Order Date",
        "Region",
        "Product",
        "Category",
        "Quantity",
        "Unit Price",
        "Sales"
    ]
)

# Save cleaned dataset
df.to_csv(
    output_folder / "cleaned_sales.csv",
    index=False
)

print("\n===== CLEANED DATASET =====")
print(df.shape)

# ==========================================
# 5. OVERALL SALES ANALYSIS
# ==========================================

total_sales = df["Sales"].sum()
total_orders = len(df)
total_units = df["Quantity"].sum()
average_sale = df["Sales"].mean()

print("\n===== OVERALL SALES PERFORMANCE =====")
print(f"Total sales: €{total_sales:,.2f}")
print(f"Total orders: {total_orders}")
print(f"Total units sold: {total_units}")
print(f"Average sales per order: €{average_sale:,.2f}")

# ==========================================
# 6. SALES BY PRODUCT
# ==========================================

product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY PRODUCT =====")
print(product_sales.round(2))

product_sales.to_csv(
    output_folder / "sales_by_product.csv"
)

# ==========================================
# 7. SALES BY CATEGORY
# ==========================================

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY CATEGORY =====")
print(category_sales.round(2))

category_sales.to_csv(
    output_folder / "sales_by_category.csv"
)

# ==========================================
# 8. SALES BY REGION
# ==========================================

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SALES BY REGION =====")
print(region_sales.round(2))

region_sales.to_csv(
    output_folder / "sales_by_region.csv"
)

# ==========================================
# 9. MONTHLY SALES ANALYSIS
# ==========================================

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
    .sort_index()
)

print("\n===== MONTHLY SALES =====")
print(monthly_sales.round(2))

monthly_sales.to_csv(
    output_folder / "monthly_sales.csv"
)

# ==========================================
# 10. CREATE VISUALISATIONS
# ==========================================

# Chart 1: Sales by product

plt.figure(figsize=(9, 5))
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales (€)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_folder / "sales_by_product.png")
plt.close()

# Chart 2: Sales by region

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales (€)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output_folder / "sales_by_region.png")
plt.close()

# Chart 3: Monthly sales

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Performance")
plt.xlabel("Month")
plt.ylabel("Sales (€)")
plt.grid(True)
plt.tight_layout()
plt.savefig(output_folder / "monthly_sales.png")
plt.close()

# ==========================================
# 11. FINAL MESSAGE
# ==========================================

print("\n===== ANALYSIS COMPLETED =====")
print("Reports and charts saved in the output folder.")
