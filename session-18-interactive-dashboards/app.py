import pandas as pd
import streamlit as st


@st.cache_data
def load_expenses() -> pd.DataFrame:
    expenses = pd.DataFrame([
        {"date": "2026-01-05", "category": "Food", "amount": 45.0},
        {"date": "2026-01-12", "category": "Transport", "amount": 30.0},
        {"date": "2026-01-20", "category": "Food", "amount": 62.5},
        {"date": "2026-02-03", "category": "Housing", "amount": 800.0},
        {"date": "2026-02-28", "category": "Entertainment", "amount": 120.0},
    ])
    expenses["date"] = pd.to_datetime(expenses["date"])
    return expenses


expenses = load_expenses()
if "added_expenses" not in st.session_state:
    st.session_state.added_expenses = []

st.title("Expense Dashboard")
st.caption("Explore spending and add new expense records")

st.sidebar.header("Filters")
categories = st.sidebar.multiselect(
    "Categories",
    expenses["category"].unique().tolist(),
    default=expenses["category"].unique().tolist(),
)
minimum_amount = st.sidebar.slider("Minimum amount", 0.0, 800.0, 0.0, 10.0)

filtered = expenses[
    expenses["category"].isin(categories)
    & (expenses["amount"] >= minimum_amount)
].copy()

added = pd.DataFrame(st.session_state.added_expenses)
if not added.empty:
    added["date"] = pd.to_datetime(added["date"])
    combined = pd.concat([filtered, added], ignore_index=True)
else:
    combined = filtered

col1, col2 = st.columns(2)
col1.metric("Filtered Total", f"${combined['amount'].sum():,.2f}")
col2.metric("Transactions", len(combined))

charts_tab, data_tab = st.tabs(["Charts", "Data"])

with charts_tab:
    if combined.empty:
        st.info("No records match the current filters.")
    else:
        category_totals = combined.groupby("category")["amount"].sum()
        st.subheader("Spending by Category")
        st.bar_chart(category_totals)

        time_totals = combined.groupby("date")["amount"].sum()
        st.subheader("Spending Over Time")
        st.line_chart(time_totals)

with data_tab:
    if combined.empty:
        st.info("Adjust the filters to show transactions.")
    else:
        st.dataframe(combined.sort_values("date", ascending=False), use_container_width=True)

with st.sidebar:
    st.divider()
    st.subheader("Add Expense")
    with st.form("add_expense"):
        category = st.selectbox("Category", expenses["category"].unique().tolist())
        amount = st.number_input("Amount", min_value=0.01, step=0.01)
        date = st.date_input("Date")
        submitted = st.form_submit_button("Add")

    if submitted:
        st.session_state.added_expenses.append({
            "date": str(date),
            "category": category,
            "amount": float(amount),
        })
        st.success("Expense added")
