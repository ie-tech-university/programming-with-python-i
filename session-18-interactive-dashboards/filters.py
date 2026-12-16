from datetime import date

import pandas as pd
import streamlit as st

expenses = pd.DataFrame({
    "date": ["2026-01-03", "2026-01-07", "2026-01-14", "2026-01-27", "2026-02-05",
             "2026-02-11", "2026-02-23", "2026-03-05", "2026-03-08", "2026-03-20"],
    "category": ["Food", "Housing", "Entertainment", "Transport", "Housing",
                 "Entertainment", "Food", "Housing", "Transport", "Health"],
    "description": ["Groceries", "January rent", "Cinema", "Train to Toledo", "February rent",
                    "Concert ticket", "Groceries", "March rent", "Taxi", "Dentist"],
    "amount": [54.20, 850.00, 9.90, 24.60, 850.00, 45.00, 57.10, 850.00, 18.25, 120.00],
})
expenses["date"] = pd.to_datetime(expenses["date"])

st.title("Expenses: January to March 2026")

# TODO: st.sidebar filters
with st.sidebar:
    st.header("Filters")
    options = sorted(expenses["category"].unique())
    categories = st.multiselect("Categories", options, default=options)
    low, high = st.slider("Amount ($)", 0, 1000, (0, 1000))
    days = st.date_input("Dates", (date(2026, 1, 1), date(2026, 3, 31)))

# TODO: Filter df based on selections
mask = expenses["category"].isin(categories) & expenses["amount"].between(low, high)
if len(days) == 2:
    start, end = pd.to_datetime(days)
    mask = mask & expenses["date"].between(start, end)
filtered = expenses[mask]

# TODO: Display filtered data and summary
if filtered.empty:
    st.info("No expenses match these filters. Try more categories or a wider amount or date range.")
else:
    col1, col2 = st.columns(2)
    col1.metric("Spent in the filtered expenses", f"${filtered['amount'].sum():,.2f}")
    col2.metric("Number of expenses", len(filtered))
    st.dataframe(filtered)
