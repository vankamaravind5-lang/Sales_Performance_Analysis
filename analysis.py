import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_2000_members.csv")

df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# Total Sales
print("Total Sales:", df['Sales'].sum())

# Top 5 Products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)
print(top_products)

# Monthly Sales
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()

monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.show()

df['Profit_Margin_%'] = (df['Profit'] / df['Sales']) * 100

print("Average Profit Margin:", df['Profit_Margin_%'].mean())

region_sales = df.groupby('Region')['Sales'].sum()

region_sales.plot(kind='bar')
plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

category_sales = df.groupby('Category')['Sales'].sum()

category_sales.plot(kind='bar')
plt.title("Category Wise Sales")
plt.show()

top_profit = df.groupby('Product')['Profit'].sum().sort_values(ascending=False).head(5)

print(top_profit)

print(df.isnull().sum())   # Check missing values
print(df.duplicated().sum())  # Check duplicates

df = df.drop_duplicates()  # Remove duplicates

df.to_csv("cleaned_sales_data.csv", index=False)
