import streamlit as st
import pandas as pd

# Example data
expenses = pd.DataFrame({
    "date": ["2024-01-01", "2024-01-05", "2024-01-12"],
    "category": ["Food", "Transport", "Food"],
    "amount": [25, 30, 15],
})


if "counter" not in st.session_state:
    st.session_state.counter = 0

with st.sidebar:
    st.header("Filters")
    # TODO: add category filter and slider for min amount
    category = st.selectbox("Category", ["All"] + sorted(expenses["category"].unique()))
    min_amount = st.slider("Minimum amount ($)", 0, int(expenses["amount"].max()), 0)
    view = st.radio("View", ["Overview", "Detailed"])
    if st.button("Count click"):
        st.session_state.counter += 1
    st.write(f"Button clicked {st.session_state.counter} times")
    pass

# TODO: filter the dataframe, display a metric card, and show a table of results
filtered = expenses[expenses["amount"] >= min_amount]
if category != "All":
    filtered = filtered[filtered["category"] == category]

if filtered.empty:
    st.info("No expenses match these filters. Choose another category or lower the minimum amount.")
else:
    st.metric("Filtered total ($)", f"{filtered['amount'].sum():,.2f}", help=f"{len(filtered)} expenses")
    if view == "Overview":
        st.dataframe(filtered.groupby("category", as_index=False)["amount"].sum())
    else:
        st.dataframe(filtered)
