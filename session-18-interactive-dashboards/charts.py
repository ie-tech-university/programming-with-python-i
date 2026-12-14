# Exercise 3 - run with: uv run streamlit run charts.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-03", "2026-01-07", "2026-01-15", "2026-01-20", "2026-02-02", "2026-02-10", "2026-02-18"]),
    "category": ["Food", "Housing", "Transport", "Food", "Entertainment", "Food", "Transport"],
    "amount": [54.2, 850.0, 20.0, 32.5, 45.0, 61.3, 12.0],
})

st.title("Spending Charts")

st.subheader("Expenses by category")
st.bar_chart(df.groupby("category")["amount"].sum())

st.subheader("Spending over time")
st.line_chart(df.sort_values("date").set_index("date")["amount"].cumsum(), y_label="Cumulative spending ($)")
