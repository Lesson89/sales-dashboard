import pyodbc
import pandas as pd
import streamlit as st

import plotly.express as px

# ----------------------------
# DATABASE CONNECTION
# ----------------------------
server = r"DESKTOP-VGRANCM\MSSQLSERVER01"
database = "BI_Dashboard"

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

query = "SELECT * FROM Sales"
df = pd.read_sql(query, conn)

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="BI Dashboard", layout="wide")

st.title("📊 Sales BI Dashboard (SQL Server)")

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
st.sidebar.header("Filters")

# Try to auto-detect columns safely
columns = df.columns.tolist()

# Example filters (only if columns exist)
if "Region" in columns:
    region = st.sidebar.multiselect("Select Region", df["Region"].unique())
    if region:
        df = df[df["Region"].isin(region)]

if "Product" in columns:
    product = st.sidebar.multiselect("Select Product", df["Product"].unique())
    if product:
        df = df[df["Product"].isin(product)]

# ----------------------------
# KPI CARDS
# ----------------------------
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

# Adjust column names if needed
if "SalesAmount" in columns:
    total_sales = df["SalesAmount"].sum()
    avg_sales = df["SalesAmount"].mean()
else:
    total_sales = len(df)
    avg_sales = 0

col1.metric("Total Records", len(df))
col2.metric("Total Sales", f"{total_sales:,.2f}")
col3.metric("Average Sales", f"{avg_sales:,.2f}")

# ----------------------------
# DATA TABLE
# ----------------------------
st.subheader("Raw Data")
st.dataframe(df)

# ----------------------------
# CHARTS
# ----------------------------

# Sales by Product
if "Product" in columns and "SalesAmount" in columns:
    st.subheader("Sales by Product")
    fig1 = px.bar(df, x="Product", y="SalesAmount", color="Product")
    st.plotly_chart(fig1, use_container_width=True)

# Sales by Region
if "Region" in columns and "SalesAmount" in columns:
    st.subheader("Sales by Region")
    fig2 = px.pie(df, names="Region", values="SalesAmount")
    st.plotly_chart(fig2, use_container_width=True)

# Time Series (if Date exists)
if "Date" in columns and "SalesAmount" in columns:
    df["Date"] = pd.to_datetime(df["Date"])
    df_time = df.groupby("Date")["SalesAmount"].sum().reset_index()

    st.subheader("Sales Trend Over Time")
    fig3 = px.line(df_time, x="Date", y="SalesAmount")
    st.plotly_chart(fig3, use_container_width=True)