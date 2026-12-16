import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

expenses = pd.DataFrame({
    "date": ["2026-01-03", "2026-01-07", "2026-01-14", "2026-01-27", "2026-02-05",
             "2026-02-11", "2026-02-23", "2026-03-05", "2026-03-08", "2026-03-20"],
    "category": ["Food", "Housing", "Entertainment", "Transport", "Housing",
                 "Entertainment", "Food", "Housing", "Transport", "Health"],
    "description": ["Groceries", "January rent", "Cinema", "Train to Toledo", "February rent",
                    "Concert ticket", "Groceries", "March rent", "Taxi", "Dentist"],
    "amount": [54.20, 850.00, 9.90, 24.60, 850.00, 45.00, 57.10, 850.00, 18.25, 120.00],
})
expenses["date"] = pd.to_datetime(expenses["date"])

st.title("Spending charts: January to March 2026")

# TODO: st.bar_chart or matplotlib bar chart
totals = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
fig, ax = plt.subplots()
ax.bar(totals.index, totals.values)
ax.set_title("Total spent by category")
ax.set_ylabel("Amount ($)")
st.pyplot(fig)

# TODO: st.line_chart for time series
st.subheader("Spending over time ($ per day)")
by_date = expenses.groupby("date")["amount"].sum()
st.line_chart(by_date)
