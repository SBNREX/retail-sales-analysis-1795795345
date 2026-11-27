import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob, os

os.makedirs("visualizations", exist_ok=True)
sns.set_theme(style="whitegrid")

df = pd.read_excel(glob.glob("data/*.xlsx")[0])
print("Original dataset:", df.shape)

df.dropna(subset=["CustomerID", "Description"], inplace=True)
df = df[(df.Quantity > 0) & (df.UnitPrice > 0)].drop_duplicates()

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

monthly = df.groupby("Month").Revenue.sum()
monthly.plot(figsize=(12,5), marker="o", title="Monthly Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/monthly_revenue.png")
plt.close()

countries = df.groupby("Country").Revenue.sum().nlargest(10)
countries.sort_values().plot(kind="barh", title="Top 10 Countries by Revenue")
plt.tight_layout()
plt.savefig("visualizations/top_countries.png")
plt.close()

products = df.groupby("Description").Quantity.sum().nlargest(10)
products.sort_values().plot(kind="barh", title="Top 10 Products")
plt.tight_layout()
plt.savefig("visualizations/top_products.png")
plt.close()

sns.histplot(df.Revenue, bins=50)
plt.title("Revenue Distribution")
plt.tight_layout()
plt.savefig("visualizations/revenue_distribution.png")
plt.close()

sns.heatmap(df[["Quantity","UnitPrice","Revenue"]].corr(), annot=True)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

with open("insights.txt","w") as f:
    f.write(f"Records analyzed: {len(df):,}\n")
    f.write(f"Total revenue: {df.Revenue.sum():,.2f}\n")
    f.write(f"Unique customers: {df.CustomerID.nunique():,}\n")
    f.write(f"Best revenue month: {monthly.idxmax()}\n")
    f.write(f"Top country: {countries.idxmax()}\n")
    f.write(f"Top product: {products.idxmax()}\n")

print(open("insights.txt").read())
