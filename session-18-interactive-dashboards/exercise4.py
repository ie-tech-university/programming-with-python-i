# Save as dashboard.py
import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "date": ["2026-10-01", "2026-10-02", "2026-10-03"],
    "category": ["Salary", "Food", "Transport"],
    "amount": [3000.00, 45.50, 12.00],
})

st.title("Main Title")
st.dataframe(df)

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("add"):
    description = st.text_input("Description")
    amount = st.number_input("Amount")
    category = st.selectbox("Category", ["Food", "Transport", "Housing"])
    if st.form_submit_button("Add"):
        st.session_state.expenses.append(
            {"description": description, "amount": amount, "category": category}
        )

st.write(st.session_state.expenses)
st.write("Total:", sum(item["amount"] for item in st.session_state.expenses))