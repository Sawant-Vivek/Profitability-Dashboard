# Profitability Dashboard - Project
This repository contains Jupyter notebooks and a Streamlit dashboard to analyze and visualize profitability drivers using the Superstore dataset.

## Files
- notebooks/01_data_cleaning.ipynb
- notebooks/02_eda_profitability.ipynb
- notebooks/03_forecasting.ipynb
- app.py (Streamlit dashboard)
- requirements.txt

## How to use
1. Run the cleaning notebook to create `data/cleaned_superstore.csv`.
2. Run EDA and forecasting notebooks.
3. Launch dashboard: `streamlit run app.py`

## Notes
- Forecasting notebook uses Prophet; install via `pip install prophet`.
- Change paths accordingly
