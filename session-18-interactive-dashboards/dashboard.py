# Exercise 1 - run with: uv run streamlit run dashboard.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-01", "2026-01-03", "2026-01-07", "2026-01-15", "2026-01-20", "2026-02-01"]),
    "category": ["Salary", "Food", "Housing", "Transport", "Food", "Salary"],
    "amount": [3000.0, 54.2, 850.0, 20.0, 32.5, 3000.0],
    "type": ["income", "expense", "expense", "expense", "expense", "income"],
})

st.title("Personal Budget Dashboard")

income = df.loc[df["type"] == "income", "amount"].sum()
expenses = df.loc[df["type"] == "expense", "amount"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Income", f"${income:,.2f}")
col2.metric("Expenses", f"${expenses:,.2f}")
col3.metric("Balance", f"${income - expenses:,.2f}")

st.subheader("Transactions")
st.dataframe(df, hide_index=True)
