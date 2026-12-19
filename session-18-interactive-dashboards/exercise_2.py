import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-01", "2026-01-05",
             "2026-01-05", "2026-01-12", "2026-01-12"],
    "category": ["Income", "Food", "Transport", "Food", "Food", "Housing"],
    "amount": [2000, 25, 30, 5, 15, 800]
})
df["date"] = pd.to_datetime(df["date"]).dt.date

st.title("Filtered budget")
with st.sidebar:
    st.header("Filters")
    categories = st.multiselect("Categories", sorted(df["category"].unique()),
                                help="Leave empty to include all categories.")
    low, high = st.slider("Amount ($)", 0.0, float(df["amount"].max()),
                          (0.0, float(df["amount"].max())))
    dates = st.date_input("Date range", (df["date"].min(), df["date"].max()))

if len(dates) != 2:
    st.info("Select both a start date and an end date.")
    st.stop()

filtered = df[df["amount"].between(low, high) &
              df["date"].between(dates[0], dates[1])]
if categories:
    filtered = filtered[filtered["category"].isin(categories)]

st.caption(f"{dates[0]} to {dates[1]} · USD · Selected transactions only")
if filtered.empty:
    st.info("No matches. Widen the date or amount range, or clear the categories.")

income = filtered.loc[filtered["category"] == "Income", "amount"].sum()
expenses = filtered[filtered["category"] != "Income"]
spent = expenses["amount"].sum()

left, middle, right = st.columns(3)
left.metric("Income", f"${income:,.2f}")
middle.metric("Expenses", f"${spent:,.2f}")
right.metric("Balance", f"${income - spent:,.2f}")

st.dataframe(filtered, hide_index=True)
