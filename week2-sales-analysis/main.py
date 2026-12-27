"""Sales analysis: combine monthly CSVs, clean, summarise and chart."""
import calendar
import matplotlib.pyplot as plt
import pandas as pd

BASE = ("https://raw.githubusercontent.com/KeithGalli/Pandas-Data-Science-Tasks/"
        "master/SalesAnalysis/Sales_Data/Sales_{}_2019.csv")

df = pd.concat([pd.read_csv(BASE.format(m)) for m in calendar.month_name[1:]],
               ignore_index=True)
raw_rows = len(df)

# Cleaning: drop blank rows and repeated header rows, fix data types
df = df.dropna()
df = df[df["Order Date"] != "Order Date"].drop_duplicates()
df["Quantity Ordered"] = pd.to_numeric(df["Quantity Ordered"])
df["Price Each"] = pd.to_numeric(df["Price Each"])
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%y %H:%M")
df = df[df["Order Date"].dt.year == 2019]

df["Sales"] = df["Quantity Ordered"] * df["Price Each"]
df["Month"] = df["Order Date"].dt.month
parts = df["Purchase Address"].str.split(", ")
df["City"] = parts.str[1] + " (" + parts.str[2].str[:2] + ")"

monthly = df.groupby("Month")["Sales"].sum()
products = df.groupby("Product")["Quantity Ordered"].sum().sort_values(ascending=False)
cities = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

print(f"Rows: {raw_rows} raw, {len(df)} clean")
print(f"Total sales: ${df['Sales'].sum():,.0f}")
print(f"Best month: {calendar.month_name[monthly.idxmax()]} (${monthly.max():,.0f})")
print(f"Top city: {cities.index[0]} (${cities.iloc[0]:,.0f})")
print("Top 5 products by units:\n", products.head().to_string())

for data, kind, title, file in [
    (monthly, "line", "Monthly Sales (USD)", "monthly_sales.png"),
    (products.head(10), "bar", "Top 10 Products (units)", "top_products.png"),
    (cities, "bar", "Sales by City (USD)", "city_sales.png"),
]:
    plt.figure(figsize=(10, 6))
    data.plot(kind=kind, title=title)
    plt.tight_layout()
    plt.savefig(file)
    plt.close()
