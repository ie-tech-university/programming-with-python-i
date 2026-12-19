import pandas as pd
import streamlit as st

expenses = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-05", "2026-01-12"],
    "category": ["Food", "Transport", "Food"],
    "amount": [25, 30, 15],
})

if "counter" not in st.session_state:
    st.session_state.counter = 0

with st.sidebar:
    st.header("Filters")
    category = st.selectbox("Category", ["All", "Food", "Transport"])
    minimum = st.slider("Minimum amount ($)", 0, 30, 0)
    if st.button("Increase counter"):
        st.session_state.counter += 1
    st.write("Counter:", st.session_state.counter)

filtered = expenses[expenses["amount"] >= minimum]
if category != "All":
    filtered = filtered[filtered["category"] == category]

st.title("January 2026 expenses")
total = filtered["amount"].sum()
st.metric("Filtered expenses", f"${total:.2f}")
details = st.toggle("Show details")

if filtered.empty:
    st.info("No matches. Lower the minimum amount or select All.")
elif details:
    st.dataframe(filtered, hide_index=True)
else:
    st.bar_chart(filtered.groupby("category")["amount"].sum())
