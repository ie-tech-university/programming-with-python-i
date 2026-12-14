# Save as dashboard.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": ["2026-10-01", "2026-10-02", "2026-10-03"],
    "category": ["Salary", "Food", "Transport"],
    "amount": [3000.00, 45.50, 12.00],
})
df["date"] = pd.to_datetime(df["date"])

st.sidebar.header("Filters")
categories = st.sidebar.multiselect(
    "Category",
    sorted(df["category"].unique()),
    default=sorted(df["category"].unique()),
)
low, high = st.sidebar.slider(
    "Amount",
    min_value=float(df["amount"].min()),
    max_value=float(df["amount"].max()),
    value=(float(df["amount"].min()), float(df["amount"].max())),
)
picked = st.sidebar.date_input(
    "Date range",
    value=(df["date"].min().date(), df["date"].max().date()),
)
if not isinstance(picked, tuple) or len(picked) < 2:
    st.stop()
start, end = picked

filtered = df[
    df["category"].isin(categories)
    & df["amount"].between(low, high)
    & df["date"].between(pd.Timestamp(start), pd.Timestamp(end))
]

st.title("Main Title")
st.write("Any text or data")
st.dataframe(filtered)
st.metric("Total", f"${filtered['amount'].sum():,.2f}")