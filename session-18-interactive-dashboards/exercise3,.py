# Save as dashboard.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": ["2026-10-01", "2026-10-02", "2026-10-03"],
    "category": ["Salary", "Food", "Transport"],
    "amount": [3000.00, 45.50, 12.00],
})

st.title("Main Title")
st.dataframe(df)         # Interactive table
st.metric("Revenue", "$10,000", "+5%")

expenses = df[df["category"] != "Salary"]
st.subheader("Expenses by category ($)")
st.bar_chart(expenses.groupby("category")["amount"].sum())
st.subheader("Spending over time ($)")
st.line_chart(expenses.groupby("date")["amount"].sum())

