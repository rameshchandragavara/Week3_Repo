# Week 3, Labs 4 and 5: clean, join, check and aggregate.
# Needs sales_raw.csv, cities.csv and weather.json in this folder.
# Run it with: python transform.py
# It prints 981 clean rows, a table of orders by region,
# and saves sales_clean.csv.
import pandas as pd

# Lab 4: clean and join
df = pd.read_csv("sales_raw.csv")
df = df.drop_duplicates()
df["city"] = df["city"].str.strip().str.title()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df = df.dropna(subset=["amount"])
df["amount"] = df["amount"].astype(int)
cities = pd.read_csv("cities.csv")
weather = pd.read_json("weather.json")
out = df.merge(cities, on="city", how="left")
out = out.merge(weather, on="city", how="left")
print(len(out), "clean rows")

# Lab 5: three quality checks, then aggregate and save
assert out["order_id"].is_unique, "Duplicate order_id"
assert out["amount"].between(1, 100000).all(), "Bad amount"
assert out["region"].notna().all(), "Unknown city"
print(out.groupby("region")["amount"].agg(["count", "sum"]))
out.to_csv("sales_clean.csv", index=False)
