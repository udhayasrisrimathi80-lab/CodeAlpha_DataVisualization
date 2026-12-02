import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
os.makedirs("visuals", exist_ok=True)

df = pd.read_csv("train.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

# Visual 1: Monthly sales trend, one line per year
monthly = df.pivot_table(index="Month", columns="Year", values="Sales", aggfunc="sum")
monthly.plot(marker="o", figsize=(10, 5))
plt.title("Monthly Sales Trend by Year")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("visuals/1_monthly_trend_by_year.png")
plt.close()

# Visual 2: Heatmap, Region vs Category
heat = df.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum")
plt.figure(figsize=(8, 5))
sns.heatmap(heat, annot=True, fmt=".0f", cmap="Blues")
plt.title("Sales Heatmap: Region vs Category")
plt.tight_layout()
plt.savefig("visuals/2_region_category_heatmap.png")
plt.close()

# Visual 3: Top 10 States by sales
states = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(9, 6))
sns.barplot(x=states.values, y=states.index)
plt.title("Top 10 States by Sales")
plt.xlabel("Total Sales")
plt.ylabel("State")
plt.tight_layout()
plt.savefig("visuals/3_top_states.png")
plt.close()

# Visual 4: Top 10 Products by sales
prods = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(11, 6))
sns.barplot(x=prods.values, y=[p[:40] for p in prods.index])
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("visuals/4_top_products.png")
plt.close()

# Visual 5: Dashboard (4 charts in one image)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Superstore Sales Dashboard (2015-2018)", fontsize=16)

cat = df.groupby("Category")["Sales"].sum()
axes[0, 0].bar(cat.index, cat.values)
axes[0, 0].set_title("Sales by Category")

reg = df.groupby("Region")["Sales"].sum()
axes[0, 1].bar(reg.index, reg.values)
axes[0, 1].set_title("Sales by Region")

yr = df.groupby("Year")["Sales"].sum()
axes[1, 0].plot(yr.index, yr.values, marker="o")
axes[1, 0].set_xticks(yr.index)
axes[1, 0].set_title("Yearly Sales")

seg = df.groupby("Segment")["Sales"].sum()
axes[1, 1].pie(seg.values, labels=seg.index, autopct="%1.1f%%")
axes[1, 1].set_title("Sales Share by Segment")

plt.tight_layout()
plt.savefig("visuals/5_dashboard.png")
plt.close()

print("All 5 visuals saved in 'visuals' folder!")