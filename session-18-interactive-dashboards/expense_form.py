import pandas as pd
import streamlit as st

CATEGORIES = ["Food", "Transport", "Housing", "Entertainment", "Health", "Other"]

st.title("Add expenses")

# TODO: st.session_state for expenses list
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# TODO: Form with st.text_input, st.number_input, st.selectbox
with st.form("add_expense"):
    description = st.text_input("Description")
    amount = st.number_input("Amount ($)", min_value=0.0, step=1.0)
    category = st.selectbox("Category", CATEGORIES)
    submitted = st.form_submit_button("Add expense")

# TODO: On submit, append to session_state
if submitted:
    description = description.strip()
    if description == "":
        st.error("Please enter a description.")
    elif amount <= 0:
        st.error("The amount must be positive.")
    else:
        st.session_state.expenses.append(
            {"description": description, "category": category, "amount": amount}
        )
        st.success(f"Added {description}: ${amount:.2f}")

# TODO: Display running total
total = 0.0
for expense in st.session_state.expenses:
    total = total + expense["amount"]

st.metric("Running total (this session)", f"${total:,.2f}")
if len(st.session_state.expenses) == 0:
    st.info("No expenses yet. Add one with the form above.")
else:
    st.dataframe(pd.DataFrame(st.session_state.expenses))
