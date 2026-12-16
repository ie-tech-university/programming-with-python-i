# Save as dashboard.py
import streamlit as st
import pandas as pd

transactions = pd.DataFrame({
    "date": ["2026-01-02", "2026-01-03", "2026-01-05", "2026-01-07", "2026-01-10", "2026-01-15", "2026-01-22"],
    "type": ["Income", "Expense", "Expense", "Expense", "Expense", "Income", "Expense"],
    "category": ["Salary", "Food", "Transport", "Housing", "Food", "Freelance", "Entertainment"],
    "description": ["January salary", "Groceries", "Metro card top-up", "January rent",
                    "Lunch with classmates", "Website project", "Cinema"],
    "amount": [1800.00, 54.20, 20.00, 850.00, 14.50, 300.00, 9.90],
})

income = transactions[transactions["type"] == "Income"]["amount"].sum()
spent = transactions[transactions["type"] == "Expense"]["amount"].sum()
balance = income - spent

# TODO: st.title, st.metric for income/expenses/balance
st.title("Budget Dashboard: January 2026")

col1, col2, col3 = st.columns(3)
col1.metric("Income in January", f"${income:,.2f}")
col2.metric("Expenses in January", f"${spent:,.2f}")
col3.metric("Balance in January", f"${balance:,.2f}")

# TODO: st.dataframe with sample data
st.subheader("All transactions")
st.dataframe(transactions)
