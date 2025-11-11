# Streamlit dashboard for Profitability Optimization
# Run with: streamlit run app.py --server.port 8501
import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(layout='wide', page_title='Profitability Dashboard')

st.title('Business Profitability Optimization Dashboard')

DATA_PATH = './data/cleaned_superstore.csv'
if not os.path.exists(DATA_PATH):
    st.warning('Cleaned data not found. Place cleaned_superstore.csv in the data/ folder. Run notebooks first or upload the CSV.')
else:
    df = pd.read_csv(DATA_PATH, parse_dates=['Order Date'])
    st.sidebar.header('Filters')
    years = sorted(df['Order_Year'].dropna().unique().astype(int).tolist())
    year = st.sidebar.selectbox('Year', options=[None]+years, index=0)
    categories = df['Category'].unique().tolist()
    cat = st.sidebar.multiselect('Category', options=categories, default=categories)

    filt = df.copy()
    if year:
        filt = filt[filt['Order_Year']==year]
    if cat:
        filt = filt[filt['Category'].isin(cat)]

    # KPIs
    col1, col2, col3 = st.columns(3)
    col1.metric('Total Sales', f"{filt['Sales'].sum():,.0f}")
    col2.metric('Total Profit', f"{filt['Profit'].sum():,.0f}")
    margin = (filt['Profit'].sum()/filt['Sales'].sum())*100 if filt['Sales'].sum()!=0 else 0
    col3.metric('Profit Margin', f"{margin:.2f}%")

    # Profit by Category
    st.subheader('Profit by Category')
    summary_df = pd.read_csv('./data/summary_profit_by_category.csv')
    summary_df.dropna(subset=['Category', 'Profit'], inplace=True)
    fig1 = px.bar(summary_df, x='Category', y='Profit',
                  title='Profit by Category (from summary file)', text_auto=True)
    st.plotly_chart(fig1, use_container_width=True)
    st.dataframe(summary_df, use_container_width=True)
    prof_cat = summary_df.groupby('Category')['Profit'].sum().reset_index().sort_values('Profit', ascending=False)
    fig1 = px.bar(prof_cat, x='Category', y='Profit')
    st.plotly_chart(fig1, use_container_width=True)

    # Top Sub-Category table
    st.subheader('Top Sub-Categories')
    top_sub = filt.groupby('Sub-Category').agg({'Sales':'sum','Profit':'sum','Quantity':'sum'}).reset_index()
    top_sub = top_sub.sort_values('Profit', ascending=False).head(15)
    st.dataframe(top_sub, use_container_width=True)

    # Discount vs Profit
    if 'Discount' in filt.columns:
        st.subheader('Discount vs Profit (scatter)')
        fig2 = px.scatter(filt.sample(min(2000,len(filt))), x='Discount', y='Profit', hover_data=['Sub-Category','Category'])
        st.plotly_chart(fig2, use_container_width=True)

    # Forecast (if generated)
    if os.path.exists('./data/sales_forecast.csv'):
        st.subheader('Sales Forecast (next periods)')
        fc = pd.read_csv('./data/sales_forecast.csv', parse_dates=['ds'])
        st.line_chart(fc.set_index('ds')['yhat'])
    else:
        st.info('Run forecasting notebook to generate sales forecast CSV.')