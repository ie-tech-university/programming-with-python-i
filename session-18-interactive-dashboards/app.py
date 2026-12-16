# TODO: Complete dashboard combining all exercises
# @st.cache_data for data loading
# Sidebar filters
# Metrics row with st.columns
# Charts tab and Data tab with st.tabs
# Expense entry form
from datetime import date

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Budget Dashboard", layout="wide")

CATEGORIES = ["Food", "Transport", "Housing", "Entertainment", "Health", "Other"]


@st.cache_data
def load_expenses(path: str) -> pd.DataFrame:
    loaded = pd.read_csv(path)
    loaded["date"] = pd.to_datetime(loaded["date"], errors="coerce")
    loaded["amount"] = pd.to_numeric(loaded["amount"], errors="coerce")
    return loaded.dropna(subset=["date", "amount"])


try:
    loaded = load_expenses("expenses.csv")
except FileNotFoundError:
    st.error("expenses.csv was not found. Put it in the same folder as app.py.")
    st.stop()

if "new_expenses" not in st.session_state:
    st.session_state.new_expenses = []

st.title("Budget Dashboard")
col1, col2, col3 = st.columns(3)
charts_tab, data_tab, form_tab = st.tabs(["Charts", "Data", "Add expense"])

with form_tab:
    with st.form("add_expense"):
        new_date = st.date_input("Date", date(2026, 3, 31))
        description = st.text_input("Description")
        category = st.selectbox("Category", CATEGORIES)
        amount = st.number_input("Amount ($)", min_value=0.0, step=1.0)
        submitted = st.form_submit_button("Add expense")

    if submitted:
        description = description.strip()
        if description == "":
            st.error("Please enter a description.")
        elif amount <= 0:
            st.error("The amount must be positive.")
        else:
            st.session_state.new_expenses.append({
                "date": pd.Timestamp(new_date),
                "category": category,
                "description": description,
                "amount": amount,
            })
            st.success(f"Added {description}: ${amount:.2f}")
    st.caption(f"Expenses added this session: {len(st.session_state.new_expenses)}")

if len(st.session_state.new_expenses) > 0:
    expenses = pd.concat([loaded, pd.DataFrame(st.session_state.new_expenses)], ignore_index=True)
else:
    expenses = loaded

with st.sidebar:
    st.header("Filters")
    options = sorted(expenses["category"].unique())
    categories = st.multiselect("Categories", options, default=options)
    max_amount = int(expenses["amount"].max()) + 1
    low, high = st.slider("Amount ($)", 0, max_amount, (0, max_amount))
    first_day = expenses["date"].min().date()
    last_day = expenses["date"].max().date()
    days = st.date_input("Dates", (first_day, last_day))

mask = expenses["category"].isin(categories) & expenses["amount"].between(low, high)
if len(days) == 2:
    start, end = pd.to_datetime(days)
    mask = mask & expenses["date"].between(start, end)
filtered = expenses[mask]

col1.metric("Spent (filtered)", f"${filtered['amount'].sum():,.2f}")
col2.metric("Number of expenses", len(filtered))
if filtered.empty:
    col3.metric("Top category", "-")
else:
    totals = filtered.groupby("category")["amount"].sum().sort_values(ascending=False)
    col3.metric("Top category", totals.index[0], f"${totals.iloc[0]:,.2f}", delta_color="off")

with charts_tab:
    if filtered.empty:
        st.info("No expenses match these filters. Try more categories or a wider range.")
    else:
        st.subheader("Total by category ($)")
        st.bar_chart(totals)
        st.subheader("Spending over time ($ per day)")
        st.line_chart(filtered.groupby("date")["amount"].sum())

with data_tab:
    if filtered.empty:
        st.info("No expenses match these filters. Try more categories or a wider range.")
    else:
        st.dataframe(filtered.sort_values("date"))
