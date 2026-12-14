# Exercise 2 - run with: uv run streamlit run filters.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-03", "2026-01-07", "2026-01-15", "2026-01-20", "2026-02-02", "2026-02-10", "2026-02-18"]),
    "category": ["Food", "Housing", "Transport", "Food", "Entertainment", "Food", "Transport"],
    "amount": [54.2, 850.0, 20.0, 32.5, 45.0, 61.3, 12.0],
})

st.title("Expense Explorer")

categories = st.sidebar.multiselect("Category", sorted(df["category"].unique()),
                                    default=sorted(df["category"].unique()))
min_amount, max_amount = st.sidebar.slider("Amount", 0.0, float(df["amount"].max()),
                                           (0.0, float(df["amount"].max())))
dates = st.sidebar.date_input("Date range", (df["date"].min().date(), df["date"].max().date()))

filtered = df[df["category"].isin(categories) & df["amount"].between(min_amount, max_amount)]
if len(dates) == 2:  # while the user is picking, only one date is selected
    start, end = pd.to_datetime(dates[0]), pd.to_datetime(dates[1])
    filtered = filtered[filtered["date"].between(start, end)]

st.write(f"Showing **{len(filtered)}** of {len(df)} expenses, total **${filtered['amount'].sum():,.2f}**")
st.dataframe(filtered, hide_index=True)
if not filtered.empty:
    st.write(filtered.groupby("category")["amount"].sum())
