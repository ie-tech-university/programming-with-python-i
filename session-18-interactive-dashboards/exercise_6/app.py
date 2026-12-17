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
    options = expenses["category"].unique().tolist()
    categories = st.multiselect("Categories", options, default=options)
    minimum = st.slider("Minimum amount ($)", 0, 30, 0)
    pass

# TODO: filter the dataframe, display a metric card, and show a table of results
filtered = expenses[expenses["category"].isin(categories) & (expenses["amount"] >= minimum)]
if st.button("Increment counter"):
    st.session_state.counter += 1
st.write("Counter:", st.session_state.counter)
st.metric("Filtered expenses", f"${filtered['amount'].sum():,.2f}")
details = st.toggle("Detailed view")
if filtered.empty:
    st.info("Select more categories or lower the minimum amount.")
elif details:
    st.dataframe(filtered)
else:
    st.bar_chart(filtered.groupby("category")["amount"].sum())
