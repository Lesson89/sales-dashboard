import pandas as pd
import streamlit as st

st.title("Sales Dashboard (Demo Mode)")

df = pd.read_csv("sales.csv")

st.dataframe(df)