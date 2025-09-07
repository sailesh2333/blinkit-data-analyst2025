import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv("blinkit_sales_data.csv")


df.head()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.drop_duplicates()
for col in ["Price", "Quantity", "Total", "Customer Rating"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["Date", "Category", "Product", "City", "Price", "Quantity", "Total"])    
df["Total"] = (df["Price"] * df["Quantity"]).round(2)
df.info()

# Year
df["Year"] = df["Date"].dt.year

# Month number (1–12)
df["Month"] = df["Date"].dt.month

# Month-Year format (e.g., Jan-2024)
df["Month Name"] = df["Date"].dt.strftime("%b-%Y")

# Quarter (e.g., 2024Q1)
df["Quarter"] = df["Date"].dt.to_period("Q").astype(str)

# Just the date (no time)
df["Day"] = df["Date"].dt.date

# Day name (Monday, Tuesday, etc.)
df["Weekday"] = df["Date"].dt.day_name()
# Total Revenue
total_revenue = df["Total"].sum().round(2)

# Number of line items (rows in dataset)
line_items = len(df)

# Unique orders
unique_orders = df["Order ID"].nunique()

# Average Order Value (AOV)
avg_order_value = (df.groupby("Order ID")["Total"].sum().mean()).round(2)

# Display results
print("📊 Blinkit KPIs")
print(f"Total Revenue: ₹{total_revenue}")
print(f"Line Items: {line_items}")
print(f"Unique Orders: {unique_orders}")
print(f"Average Order Value: ₹{avg_order_value}")

# Group by Month Name
rev_by_month = df.groupby("Month Name", as_index=False)["Total"].sum()

# Sort by actual date order
rev_by_month["Month Name"] = pd.to_datetime(rev_by_month["Month Name"], format="%b-%Y")
rev_by_month = rev_by_month.sort_values("Month Name")

# Plot
plt.figure(figsize=(10,5))
plt.plot(rev_by_month["Month Name"], rev_by_month["Total"], marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Group by category
rev_by_category = df.groupby("Category", as_index=False)["Total"].sum()

# Sort highest to lowest
rev_by_category = rev_by_category.sort_values("Total", ascending=False)

# Plot
plt.figure(figsize=(8,5))
plt.bar(rev_by_category["Category"], rev_by_category["Total"])
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()


# Group by city
rev_by_city = df.groupby("City", as_index=False)["Total"].sum()

# Sort highest to lowest
rev_by_city = rev_by_city.sort_values("Total", ascending=False)

# Plot
plt.figure(figsize=(8,5))
plt.bar(rev_by_city["City"], rev_by_city["Total"])
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()



# Group by product
top_products = df.groupby("Product", as_index=False)["Total"].sum()

# Sort and pick top 10
top_products = top_products.sort_values("Total", ascending=False).head(10)

# Plot
plt.figure(figsize=(8,5))
plt.bar(top_products["Product"], top_products["Total"])
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()

# Count payment methods
payment_share = df["Payment Method"].value_counts(normalize=True) * 100

# Plot
plt.figure(figsize=(6,5))
plt.bar(payment_share.index, payment_share.values)
plt.title("Payment Method Share (%)")
plt.xlabel("Payment Method")
plt.ylabel("Share (%)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()

