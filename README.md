# Project-1-Zepto-Demand-
# Zepto Demand Forecast

## Run Order
1. python generate_data.py
2. python clean_data.py
3. python run_sql.py sql/01_weekly_demand.sql
4. python forecast.py
5. python run_sql.py sql/02_rank_forecast.sql
6. python backtest.py
7. python run_sql.py sql/03_cold_start.sql

# Zepto Demand Forecasting Pipeline

## Data & Cleaning
- `clean_data.py` joins raw sales, SKU master, and calendar data into `data/clean_daily_sales.csv` (30,374 rows, 33 SKUs; 242 missing `units_sold` rows preserved; `is_festive_week` counts: `0` = 25,915, `1` = 4,459).

## Forecasting Model
- `forecast.py` computes non-festive SKU/day-of-week median baselines strictly using `is_festive_week = 0` and applies festival-aware multipliers (`dt.day_of_week`).
- Overall MAE: **14.71**.
- Festive lift check (`outputs/daily_forecast.csv`):
  - Non-festive (`is_festive_week = 0`): baseline `63.79`, forecast `63.79`, actual mean `66.83`.
  - Festive (`is_festive_week = 1`): baseline `63.82`, forecast `80.79`, actual mean `83.45`.

## Outputs
- `outputs/daily_forecast.csv`
- `outputs/sku_forecast_summary.csv`
