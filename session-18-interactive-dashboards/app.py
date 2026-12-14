from datetime import date
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget Dashboard", layout="wide")


@st.cache_data
def load_data():
    data = {
        "date": ["2026-01-05", "2026-01-10", "2026-01-15", "2026-01-20"],
        "category": ["Food", "Transport", "Food", "Housing"],
        "amount": [45.0, 30.0, 62.5, 800.0],
    }
    return data


if "expenses" not in st.session_state:
    st.session_state.expenses = load_data()

df = pd.DataFrame(st.session_state.expenses)
dates = pd.to_datetime(df["date"])

st.title("Personal Budget Dashboard")

with st.sidebar:
    st.header("Filters")
    options = list(df["category"].unique())
    cats = st.multiselect("Categories", options, default=options)
    max_amt = int(df["amount"].max())
    low, high = st.slider("Amount ($)", 0, max_amt, (0, max_amt))
    days = st.date_input("Dates", (dates.min().date(), dates.max().date()))

mask = df["category"].isin(cats) & df["amount"].between(low, high)
if len(days) == 2:
    start, end = pd.to_datetime(days)
    mask &= dates.between(start, end)
filtered = df[mask]

col1, col2 = st.columns(2)
with col1:
    st.metric("Filtered Expenses", f"${filtered['amount'].sum():.2f}")
with col2:
    st.metric("Transactions", len(filtered))

tab1, tab2 = st.tabs(["Charts", "Data"])

with tab1:
    if filtered.empty:
        st.info("No expenses match these filters. Try a different category or amount.")
    else:
        st.bar_chart(filtered.groupby("category")["amount"].sum())
        st.line_chart(filtered.groupby("date")["amount"].sum())

with tab2:
    if filtered.empty:
        st.info("No expenses match these filters. Try a different category or amount.")
    else:
        st.dataframe(filtered)

st.subheader("Add Expense")
with st.form("add_expense"):
    expense_date = st.date_input("Date", date(2026, 1, 20))
    category = st.selectbox("Category", options)
    amount = st.number_input("Amount ($)", min_value=0.0, step=1.0)
    submitted = st.form_submit_button("Add expense")

if submitted:
    if amount <= 0:
        st.error("The amount must be positive.")
    else:
        st.session_state.expenses["date"].append(str(expense_date))
        st.session_state.expenses["category"].append(category)
        st.session_state.expenses["amount"].append(amount)
        st.success(f"Added {category}: ${amount:.2f}")
