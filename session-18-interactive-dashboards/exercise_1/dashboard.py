# Save as dashboard.py
import streamlit as st
import pandas as pd

# TODO: st.title, st.metric for income/expenses/balance
df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-02", "2026-01-05", "2026-01-08"]),
    "category": ["Salary", "Food", "Transport", "Food", "Housing"],
    "amount": [1800, 25, 30, 15, 800]
})
st.title("January 2026 budget ($)")
income = df.loc[df["category"] == "Salary", "amount"].sum()
expenses = df.loc[df["category"] != "Salary", "amount"].sum()
a, b, c = st.columns(3)
a.metric("Income", f"${income:,.2f}")
b.metric("Expenses", f"${expenses:,.2f}")
c.metric("Balance", f"${income - expenses:,.2f}")
# TODO: st.dataframe with sample data
st.dataframe(df)
