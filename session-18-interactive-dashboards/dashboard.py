# Save as dashboard.py
import streamlit as st
import pandas as pd

# TODO: st.title, st.metric for income/expenses/balance
st.title("Budget Dashboard: January to March 2026")

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-01-05", "2026-01-12", "2026-01-20", "2026-02-03",
                            "2026-02-15", "2026-02-28", "2026-03-10", "2026-03-22"]),
    "category": ["Food", "Transport", "Food", "Housing", "Food", "Entertainment", "Transport", "Housing"],
    "amount": [45.0, 30.0, 62.5, 800.0, 38.0, 120.0, 55.0, 800.0],
    "description": ["Groceries", "Metro", "Restaurant", "Rent", "Groceries", "Concert", "Taxi", "Rent"],
})
income = 3000.0
total_expenses = df["amount"].sum()
balance = income - total_expenses

col1, col2, col3 = st.columns(3)
col1.metric("Income (Jan-Mar, $)", f"{income:,.2f}")
col2.metric("Expenses (Jan-Mar, $)", f"{total_expenses:,.2f}")
col3.metric("Balance (Jan-Mar, $)", f"{balance:,.2f}")

# TODO: st.dataframe with sample data
st.dataframe(df)

# TODO: st.sidebar filters
all_categories = sorted(df["category"].unique())
categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
min_amount, max_amount = st.sidebar.slider(
    "Amount ($)", float(df["amount"].min()), float(df["amount"].max()),
    (float(df["amount"].min()), float(df["amount"].max())),
)
date_range = st.sidebar.date_input("Date range", (df["date"].min().date(), df["date"].max().date()))

# TODO: Filter df based on selections
filtered = df[df["category"].isin(categories) & df["amount"].between(min_amount, max_amount)]
if len(date_range) == 2:
    start, end = date_range
    filtered = filtered[(filtered["date"].dt.date >= start) & (filtered["date"].dt.date <= end)]

# TODO: Display filtered data and summary
st.subheader("Filtered expenses")
st.metric("Filtered total ($)", f"{filtered['amount'].sum():,.2f}")
st.caption(f"{len(filtered)} of {len(df)} expenses shown")
st.dataframe(filtered)

# TODO: st.bar_chart or matplotlib bar chart
st.subheader("Spending by category ($)")
st.bar_chart(filtered.groupby("category")["amount"].sum())

# TODO: st.line_chart for time series
st.subheader("Spending over time ($)")
st.line_chart(filtered.groupby("date")["amount"].sum())

# TODO: st.session_state for expenses list
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# TODO: Form with st.text_input, st.number_input, st.selectbox
st.subheader("Add an expense")
with st.form("expense_form", clear_on_submit=True):
    description = st.text_input("Description")
    amount = st.number_input("Amount ($)", min_value=0.0, step=1.0)
    category = st.selectbox("Category", ["Food", "Transport", "Housing", "Entertainment"])
    submitted = st.form_submit_button("Add expense")

# TODO: On submit, append to session_state
if submitted:
    if description.strip() and amount > 0:
        st.session_state.expenses.append({"description": description.strip(), "amount": amount, "category": category})
        st.success("Expense added")
    else:
        st.error("Enter a description and an amount above 0")

# TODO: Display running total
running_total = sum(e["amount"] for e in st.session_state.expenses)
st.metric("Running total of added expenses ($)", f"{running_total:,.2f}")
st.dataframe(pd.DataFrame(st.session_state.expenses))
