| Entry | Date | Task | Tool | What I Asked | What I Changed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AI-01 | 2026-12-22 | Setup | Gemini | Simplified Zepto setup and README | Initialized project setup and log |
| AI-27 | 2026-12-25 | A1 / Verification | Gemini | How and where to check generated files | Verified `data/` CSVs via `dir data`, row check, and File Explorer |
| AI-28 | 2026-12-25 | A2 / Cleaning | Gemini | Next step after `data/` CSVs appeared | Ran `clean_data.py` to create `data/clean_daily_sales.csv` (30,374 rows, 33 SKUs) |
| AI-33 | 2026-12-25 | A3 / Forecasting | Gemini | `KeyError: 'day_of_week'` in `forecast.py` | Derived `day_of_week` from `sale_date` and re-ran `forecast.py` |
| AI-34 | 2026-12-25 | A3 / Forecasting | Gemini | Warning-free re-run and validation | Switched to `dt.day_of_week` (MAE: 14.71) and verified festive lift (`63.79` vs `80.79`) |
