import pandas as pd

raw = pd.read_csv("data/raw_daily_sales.csv")
sku = pd.read_csv("data/sku_master.csv")
cal = pd.read_csv("data/calendar.csv")

raw["sku_id"] = raw["sku_id"].astype(str).str.strip().str.upper()
raw["sale_date"] = pd.to_datetime(raw["sale_date"])
cal["date"] = pd.to_datetime(cal["date"])

raw["selling_price"] = (
    raw["selling_price"]
    .astype(str)
    .str.replace("Rs.", "", regex=False)
    .str.replace("₹", "", regex=False)
    .str.strip()
    .astype(float)
)

df = raw.merge(sku, on="sku_id", how="left").merge(
    cal, left_on="sale_date", right_on="date", how="left"
)

df.to_csv("data/clean_daily_sales.csv", index=False)
print("Saved data/clean_daily_sales.csv | Rows:", len(df), "| SKUs:", df["sku_id"].nunique())
