# Profitability Dashboard - Project
This repository contains Jupyter notebooks and a Streamlit dashboard to analyze and visualize profitability drivers using the Superstore dataset.

## Files
- notebooks/01_data_cleaning.ipynb
- notebooks/02_eda_profitability.ipynb
- notebooks/03_forecasting.ipynb
- app.py (Streamlit dashboard)
- requirements.txt

## How to use
1. Place your `superstore.csv` in `data/` (or update paths in notebooks).
2. Run the cleaning notebook to create `data/cleaned_superstore.csv`.
3. Run EDA and forecasting notebooks.
4. Launch dashboard: `streamlit run app.py`

## Notes
- Forecasting notebook uses Prophet; install via `pip install prophet`.
- For Power BI or Tableau dashboards, export cleaned CSV and connect there.
