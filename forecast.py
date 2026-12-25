from pathlib import Path
import numpy as np
import pandas as pd

Path("outputs").mkdir(exist_ok=True)

df = pd.read_csv("data/clean_daily_sales.csv")
df["sale_date"] = pd.to_datetime(df["sale_date"])
df["day_of_week"] = df["sale_date"].dt.day_of_week
df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce")

# Non-festive baseline per SKU & day_of_week (strictly is_festive_week == 0)
non_festive = df[df["is_festive_week"] == 0].dropna(subset=["units_sold"])
dow_baseline = (
    non_festive.groupby(["sku_id", "day_of_week"])["units_sold"]
    .median()
    .rename("baseline_units")
)

# Festive lift multiplier by festival_label and category
festive = df[(df["is_festive_week"] == 1) & df["festival_label"].notna()].dropna(subset=["units_sold"])
festive = festive.merge(
    dow_baseline.reset_index(), on=["sku_id", "day_of_week"], how="left"
)
festive["ratio"] = festive["units_sold"] / festive["baseline_units"].replace(0, np.nan)
fest_mult = (
    festive.groupby(["festival_label", "category"])["ratio"]
    .median()
    .rename("fest_multiplier")
)

# Build forecast frame on clean_daily_sales
out = df.merge(dow_baseline.reset_index(), on=["sku_id", "day_of_week"], how="left")
out = out.merge(fest_mult.reset_index(), on=["festival_label", "category"], how="left")
out["fest_multiplier"] = out["fest_multiplier"].fillna(1.0)
out["forecast_units"] = np.where(
    out["is_festive_week"] == 1,
    out["baseline_units"] * out["fest_multiplier"],
    out["baseline_units"],
)
out["forecast_units"] = out["forecast_units"].clip(lower=0).round(2)

# Save daily forecast + SKU summary
out[
    [
        "sale_date",
        "sku_id",
        "category",
        "is_festive_week",
        "festival_label",
        "units_sold",
        "baseline_units",
        "forecast_units",
    ]
].to_csv("outputs/daily_forecast.csv", index=False)

summary = (
    out.groupby(["sku_id", "sku_name", "category"], as_index=False)
    .agg(
        rows=("sale_date", "count"),
        missing_units=("units_sold", lambda s: int(s.isna().sum())),
        avg_actual_units=("units_sold", "mean"),
        avg_forecast_units=("forecast_units", "mean"),
        avg_price=("selling_price", "mean"),
    )
    .round(2)
)
summary.to_csv("outputs/sku_forecast_summary.csv", index=False)

eval_df = out.dropna(subset=["units_sold"])
mae = np.mean(np.abs(eval_df["units_sold"] - eval_df["forecast_units"]))
print(f"Saved outputs/daily_forecast.csv & outputs/sku_forecast_summary.csv | MAE: {mae:.2f}")
