import os
import pandas as pd
import matplotlib.pyplot as plt

# Project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Read CSV files
interest = pd.read_csv(os.path.join(project_folder, "interest_over_time.csv"))
region = pd.read_csv(os.path.join(project_folder, "interest_by_region.csv"))

# Remove unwanted column
if "isPartial" in interest.columns:
    interest.drop(columns=["isPartial"], inplace=True)

# Convert date column
interest["date"] = pd.to_datetime(interest["date"])

print("\n========== GOOGLE SEARCH TRENDS DATA ANALYSIS ==========")

print("\nFirst 5 Rows")
print(interest.head())

print("\nDataset Information")
print(interest.info())

print("\nMissing Values")
print(interest.isnull().sum())

print("\nStatistical Summary")
print(interest.describe())

highest = interest["Cloud Computing"].max()
lowest = interest["Cloud Computing"].min()
average = interest["Cloud Computing"].mean()

print("\nHighest Search Interest:", highest)
print("Lowest Search Interest:", lowest)
print("Average Search Interest:", round(average,2))

# ---------------- Line Graph ----------------

plt.figure(figsize=(12,6))

plt.plot(
    interest["date"],
    interest["Cloud Computing"],
    marker="o",
    linewidth=2
)

plt.title("Google Search Interest Over Time")
plt.xlabel("Date")
plt.ylabel("Interest Score")
plt.grid(True)

trend_path = os.path.join(project_folder, "trend_graph.png")

plt.tight_layout()
plt.savefig(trend_path, dpi=300)
plt.close()

print("\nTrend graph saved successfully.")

# ---------------- Top Regions ----------------

top_regions = region.sort_values(
    by="Cloud Computing",
    ascending=False
).head(10)

print("\nTop 10 Regions")
print(top_regions)

plt.figure(figsize=(10,6))

plt.bar(
    top_regions["geoName"],
    top_regions["Cloud Computing"]
)

plt.title("Top 10 Regions by Search Interest")
plt.xlabel("Region")
plt.ylabel("Interest Score")
plt.xticks(rotation=45)

plt.tight_layout()

region_path = os.path.join(
    project_folder,
    "top_regions.png"
)

plt.savefig(region_path,dpi=300)
plt.close()

print("\nTop regions graph saved successfully.")

# ---------------- Monthly Average ----------------

interest["Month"] = interest["date"].dt.strftime("%b")

month_order = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

monthly_avg = (
    interest.groupby("Month")["Cloud Computing"]
    .mean()
    .reindex(month_order)
    .dropna()
)

print("\nMonthly Average Search Interest")
print(monthly_avg)

plt.figure(figsize=(10,6))

plt.bar(
    monthly_avg.index,
    monthly_avg.values
)

plt.title("Monthly Average Search Interest")
plt.xlabel("Month")
plt.ylabel("Average Interest")
plt.grid(axis="y")

monthly_path = os.path.join(
    project_folder,
    "monthly_average_trend.png"
)

plt.tight_layout()
plt.savefig(monthly_path,dpi=300)
plt.close()

print("\nMonthly average graph saved successfully.")
print("\nTrend graph saved successfully.")
print("Top regions graph saved successfully.")
print("Monthly average graph saved successfully.")
print("\nAnalysis completed successfully.")