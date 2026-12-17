# TODO: st.bar_chart or matplotlib bar chart
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-02", "2026-01-05", "2026-01-08"]),
    "category": ["Salary", "Food", "Transport", "Food", "Housing"],
    "amount": [1800, 25, 30, 15, 800]
})
spending = df[df["category"] != "Salary"]
st.subheader("Expenses by category ($)")
st.bar_chart(spending.groupby("category")["amount"].sum())
# TODO: st.line_chart for time series
st.subheader("Daily spending ($)")
st.line_chart(spending.groupby("date")["amount"].sum())
