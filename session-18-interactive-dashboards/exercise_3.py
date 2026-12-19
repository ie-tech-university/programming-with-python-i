import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-01", "2026-01-05",
             "2026-01-05", "2026-01-12", "2026-01-12"],
    "category": ["Income", "Food", "Transport", "Food", "Food", "Housing"],
    "amount": [2000, 25, 30, 5, 15, 800]
})
df["date"] = pd.to_datetime(df["date"]).dt.date

st.title("January 2026 spending")
expenses = df[df["category"] != "Income"]

if expenses.empty:
    st.info("No expenses to plot.")
else:
    by_category = expenses.groupby("category")["amount"].sum()
    by_date = expenses.groupby("date")["amount"].sum().sort_index()

    st.subheader("Expenses by category ($)")
    st.bar_chart(by_category)
    st.subheader("Daily spending ($)")
    st.line_chart(by_date)
