# Exercise 4 - run with: uv run streamlit run expense_form.py
import streamlit as st

st.title("Add Expenses")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("expense_form", clear_on_submit=True):
    description = st.text_input("Description")
    amount = st.number_input("Amount", min_value=0.0, step=1.0)
    category = st.selectbox("Category", ["Food", "Transport", "Housing", "Entertainment", "Other"])
    submitted = st.form_submit_button("Add expense")

if submitted:
    if not description.strip() or amount <= 0:
        st.error("Enter a description and an amount greater than 0.")
    else:
        st.session_state.expenses.append(
            {"description": description.strip(), "amount": amount, "category": category})
        st.success(f"Added {description} (${amount:.2f})")

total = sum(e["amount"] for e in st.session_state.expenses)
st.metric("Running total", f"${total:,.2f}")
if st.session_state.expenses:
    st.table(st.session_state.expenses)
