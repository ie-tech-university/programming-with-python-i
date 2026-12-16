import streamlit as st
import pandas as pd

# Example data
expenses = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-05", "2026-01-12"],
    "category": ["Food", "Transport", "Food"],
    "amount": [25, 30, 15],
})


if "counter" not in st.session_state:
    st.session_state.counter = 0

with st.sidebar:
    st.header("Filters")
    # TODO: add category filter and slider for min amount
    category = st.selectbox("Category", ["All"] + sorted(expenses["category"].unique()))
    min_amount = st.slider("Minimum amount ($)", 0, 50, 0)
    detailed = st.checkbox("Show detailed view")
    if st.button("Mark as reviewed"):
        st.session_state.counter = st.session_state.counter + 1
    st.caption(f"Reviewed {st.session_state.counter} time(s) this session")

# TODO: filter the dataframe, display a metric card, and show a table of results
filtered = expenses[expenses["amount"] >= min_amount]
if category != "All":
    filtered = filtered[filtered["category"] == category]

st.title("Expenses: January 2026")
st.metric("Filtered total", f"${filtered['amount'].sum():,.2f}", f"{len(filtered)} of {len(expenses)} expenses", delta_color="off")

if filtered.empty:
    st.info("No expenses match these filters. Lower the minimum amount or choose All.")
elif detailed:
    st.subheader("Detailed view")
    st.dataframe(filtered)
else:
    st.subheader("Overview: total by category ($)")
    st.table(filtered.groupby("category")["amount"].sum())
