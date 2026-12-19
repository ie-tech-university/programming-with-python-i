import pandas as pd
import streamlit as st

st.title("Expense tracker")
if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("expense_form"):
    date = st.date_input("Expense date", value=pd.Timestamp("2026-01-12").date())
    description = st.text_input("Description")
    amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)
    category = st.selectbox("Category", ["Food", "Transport", "Housing"])
    submitted = st.form_submit_button("Add expense")

if submitted:
    if not description.strip() or amount <= 0:
        st.error("Enter a description and a positive amount.")
    else:
        st.session_state.expenses.append({
            "date": date,
            "category": category,
            "description": description.strip(),
            "amount": amount
        })
        st.success("Expense added to this session.")

total = sum(item["amount"] for item in st.session_state.expenses)
st.metric("Session total", f"${total:,.2f}")
if st.session_state.expenses:
    st.dataframe(st.session_state.expenses, hide_index=True)
