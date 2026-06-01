import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configure the page
st.set_page_config(page_title="E-Commerce Analytics Dashboard", page_icon="📊", layout="wide")

st.title("📊 E-Commerce Analytics Dashboard")
st.markdown("Upload your sales data (CSV) below to dynamically generate business insights. This tool demonstrates data cleaning, KPI calculation, and interactive visualization using Pandas and Streamlit.")

# Sidebar for file upload
st.sidebar.header("Upload Data")
uploaded_file = st.sidebar.file_uploader("Upload an E-Commerce Sales CSV file", type=["csv"])

# Function to load and clean data
@st.cache_data
def load_and_clean_data(file):
    df = pd.read_csv(file)
    
    # Check expected columns loosely
    expected_cols = ['OrderDate', 'Category', 'TotalPrice', 'Region']
    if not all(col in df.columns for col in expected_cols):
        st.error("Uploaded CSV must contain 'OrderDate', 'Category', 'TotalPrice', and 'Region' columns.")
        return None
        
    # --- DATA CLEANING PHASE ---
    
    # 1. Drop rows with missing critical values (e.g., Region missing in our dirty data)
    initial_rows = len(df)
    df.dropna(subset=['Region'], inplace=True)
    rows_dropped = initial_rows - len(df)
    
    # 2. Convert OrderDate to datetime objects for time-series analysis
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    
    # Extract Month-Year for grouping
    df['MonthYear'] = df['OrderDate'].dt.to_period('M')
    
    return df, rows_dropped

if uploaded_file is not None:
    data, dropped = load_and_clean_data(uploaded_file)
    
    if data is not None:
        # Show data cleaning summary
        st.sidebar.success(f"File uploaded and cleaned successfully!")
        st.sidebar.info(f"Data Cleaning: Dropped {dropped} rows with missing values.")
        
        # --- KPI METRICS ---
        st.subheader("Executive Summary")
        
        total_revenue = data['TotalPrice'].sum()
        total_orders = len(data)
        avg_order_value = data['TotalPrice'].mean()
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Revenue", f"${total_revenue:,.2f}")
        col2.metric("Total Orders", f"{total_orders:,}")
        col3.metric("Average Order Value (AOV)", f"${avg_order_value:,.2f}")
        
        st.divider()
        
        # --- VISUALIZATIONS ---
        
        st.subheader("Market Performance")
        
        col_charts1, col_charts2 = st.columns(2)
        
        with col_charts1:
            st.markdown("#### Revenue Over Time")
            # Group by MonthYear
            monthly_revenue = data.groupby('MonthYear')['TotalPrice'].sum().reset_index()
            monthly_revenue['MonthYear'] = monthly_revenue['MonthYear'].astype(str)
            
            fig1, ax1 = plt.subplots(figsize=(10, 6))
            sns.lineplot(data=monthly_revenue, x='MonthYear', y='TotalPrice', marker='o', ax=ax1, color='#1f77b4')
            plt.xticks(rotation=45)
            plt.xlabel("Month")
            plt.ylabel("Revenue ($)")
            st.pyplot(fig1)
            
        with col_charts2:
            st.markdown("#### Sales by Category")
            category_sales = data.groupby('Category')['TotalPrice'].sum().reset_index().sort_values(by='TotalPrice', ascending=False)
            
            fig2, ax2 = plt.subplots(figsize=(10, 6))
            sns.barplot(data=category_sales, x='TotalPrice', y='Category', palette='viridis', ax=ax2)
            plt.xlabel("Total Revenue ($)")
            plt.ylabel("")
            st.pyplot(fig2)
            
        st.divider()
        
        col_charts3, col_charts4 = st.columns(2)
        
        with col_charts3:
            st.markdown("#### Regional Contribution")
            region_sales = data.groupby('Region')['TotalPrice'].sum().reset_index()
            
            fig3, ax3 = plt.subplots(figsize=(8, 8))
            ax3.pie(region_sales['TotalPrice'], labels=region_sales['Region'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
            st.pyplot(fig3)
            
        with col_charts4:
            st.markdown("#### Top 5 Most Popular Categories (By Volume)")
            top_volume = data.groupby('Category')['Quantity'].sum().reset_index().sort_values(by='Quantity', ascending=False).head(5)
            
            fig4, ax4 = plt.subplots(figsize=(10, 6))
            sns.barplot(data=top_volume, x='Category', y='Quantity', palette='magma', ax=ax4)
            plt.xlabel("Category")
            plt.ylabel("Units Sold")
            st.pyplot(fig4)
            
        st.divider()
        
        # --- RAW DATA VIEWER ---
        st.subheader("Raw Data View")
        with st.expander("Click to view raw cleaned data table"):
            st.dataframe(data.drop(columns=['MonthYear']).head(100)) # Show first 100 rows
            
else:
    st.info("👈 Please upload a CSV file from the sidebar to generate the dashboard.")
    st.markdown("If you don't have one, run `python data_generator.py` in your terminal to create a sample dataset!")
