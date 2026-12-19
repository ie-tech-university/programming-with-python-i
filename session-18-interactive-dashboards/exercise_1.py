import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-01", "2026-01-05",
             "2026-01-05", "2026-01-12", "2026-01-12"],
    "category": ["Income", "Food", "Transport", "Food", "Food", "Housing"],
    "amount": [2000, 25, 30, 5, 15, 800]
})
df["date"] = pd.to_datetime(df["date"]).dt.date

st.title("January 2026 budget · USD")
income = df.loc[df["category"] == "Income", "amount"].sum()
expenses = df[df["category"] != "Income"]
spent = expenses["amount"].sum()

left, middle, right = st.columns(3)
left.metric("Income", f"${income:,.2f}")
middle.metric("Expenses", f"${spent:,.2f}")
right.metric("Balance", f"${income - spent:,.2f}")

st.dataframe(df, hide_index=True)
