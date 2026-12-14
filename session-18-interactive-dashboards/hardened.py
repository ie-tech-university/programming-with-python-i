# Exercise 6 - run with: uv run streamlit run hardened.py
import streamlit as st
import pandas as pd

# Example data
expenses = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-05", "2026-01-12"],
    "category": ["Food", "Transport", "Food"],
    "amount": [25, 30, 15],
})
expenses["date"] = pd.to_datetime(expenses["date"])


if "counter" not in st.session_state:
    st.session_state.counter = 0

with st.sidebar:
    st.header("Filters")
    categories = st.multiselect("Category", sorted(expenses["category"].unique()),
                                default=sorted(expenses["category"].unique()))
    min_amount = st.slider("Minimum amount", 0, int(expenses["amount"].max()), 0)
    view = st.radio("View", ["Overview", "Detailed"])
    if st.button("Count a refresh"):
        st.session_state.counter += 1
    st.caption(f"Refresh counter: {st.session_state.counter}")

filtered = expenses[expenses["category"].isin(categories) & (expenses["amount"] >= min_amount)]

st.title("Expenses")
if filtered.empty:
    st.warning("No expenses match these filters. Try a lower minimum amount or more categories.")
else:
    st.metric("Filtered total", f"${filtered['amount'].sum():,.2f}",
              help=f"{len(filtered)} of {len(expenses)} expenses")
    if view == "Overview":
        st.bar_chart(filtered.groupby("category")["amount"].sum())
    else:
        st.dataframe(filtered.assign(date=filtered["date"].dt.date), hide_index=True)
