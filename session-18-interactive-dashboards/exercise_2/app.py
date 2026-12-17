# TODO: st.sidebar filters
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-02", "2026-01-05", "2026-01-08"]),
    "category": ["Salary", "Food", "Transport", "Food", "Housing"],
    "amount": [1800, 25, 30, 15, 800]
})
options = df["category"].unique().tolist()
categories = st.sidebar.multiselect("Categories", options, default=options)
limit = st.sidebar.slider("Maximum amount ($)", 0, int(df["amount"].max()), int(df["amount"].max()))
dates = st.sidebar.date_input("Date range", (df["date"].min().date(), df["date"].max().date()))
# TODO: Filter df based on selections
if len(dates) != 2:
    st.info("Select both dates.")
    st.stop()
df = df[df["category"].isin(categories) & (df["amount"] <= limit)
        & df["date"].dt.date.between(*dates)]
if df.empty:
    st.info("No matches. Select more categories or widen the amount and date range.")
# TODO: Display filtered data and summary
income = df.loc[df["category"] == "Salary", "amount"].sum()
expenses = df.loc[df["category"] != "Salary", "amount"].sum()
a, b, c = st.columns(3)
a.metric("Income", f"${income:,.2f}")
b.metric("Expenses", f"${expenses:,.2f}")
c.metric("Balance", f"${income - expenses:,.2f}")
st.dataframe(df)
