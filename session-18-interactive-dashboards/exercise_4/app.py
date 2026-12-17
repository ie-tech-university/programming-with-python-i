# TODO: st.session_state for expenses list
import streamlit as st
import pandas as pd

if "entries" not in st.session_state:
    st.session_state.entries = []
# TODO: Form with st.text_input, st.number_input, st.selectbox
with st.form("expense", clear_on_submit=True):
    name = st.text_input("Description")
    amount = st.number_input("Amount ($)", min_value=0, step=1)
    category = st.selectbox("Category", ["Food", "Transport", "Housing"])
    day = st.date_input("Expense date", pd.Timestamp("2026-01-08").date())
    submitted = st.form_submit_button("Add expense")
# TODO: On submit, append to session_state
if submitted:
    if name.strip() and amount > 0:
        st.session_state.entries.append({"date": pd.Timestamp(day), "category": category,
                                         "amount": amount, "description": name.strip()})
    else:
        st.warning("Enter a description and a positive amount.")
# TODO: Display running total
total = sum(item["amount"] for item in st.session_state.entries)
st.metric("Total expenses", f"${total:,.2f}")
st.dataframe(st.session_state.entries)
