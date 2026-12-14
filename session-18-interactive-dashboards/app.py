from datetime import date

import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget Dashboard", layout="wide")


# TODO: Complete dashboard combining all exercises
# @st.cache_data for data loading
@st.cache_data
def load_data() -> pd.DataFrame:
    """Load the sample expenses, cached so it only runs once."""
    df = pd.DataFrame({
        "date": ["2026-01-05","2026-01-12","2026-01-20","2026-02-03","2026-02-15","2026-02-28","2026-03-10","2026-03-22"],
        "category": ["Food","Transport","Food","Housing","Food","Entertainment","Transport","Housing"],
        "amount": [45.0, 30.0, 62.5, 800.0, 38.0, 120.0, 55.0, 800.0],
        "description": ["Groceries","Metro","Restaurant","Rent","Groceries","Concert","Taxi","Rent"],
    })
    df["date"] = pd.to_datetime(df["date"])
    return df


# Expenses added with the form, kept across reruns
if "added" not in st.session_state:
    st.session_state.added = []

df = load_data()
if st.session_state.added:
    df = pd.concat([df, pd.DataFrame(st.session_state.added)], ignore_index=True)

st.title("Budget Dashboard")

# Sidebar filters
all_categories = sorted(df["category"].unique())
with st.sidebar:
    st.header("Filters")
    categories = st.multiselect("Category", all_categories, default=all_categories)
    date_range = st.date_input("Date range", (df["date"].min().date(), df["date"].max().date()))

start, end = date_range if len(date_range) == 2 else (date_range[0], date_range[0])
filtered = df[df["category"].isin(categories) & df["date"].between(pd.Timestamp(start), pd.Timestamp(end))]

# Metrics row with st.columns
col1, col2, col3 = st.columns(3)
col1.metric("Total spent (EUR)", f"{filtered['amount'].sum():,.2f}")
col2.metric("Expenses", len(filtered))
col3.metric("Average (EUR)", f"{filtered['amount'].mean():,.2f}" if not filtered.empty else "-")

# Charts tab and Data tab with st.tabs
charts_tab, data_tab, add_tab = st.tabs(["Charts", "Data", "Add expense"])

with charts_tab:
    if filtered.empty:
        st.info("No expenses match the filters")
    else:
        left, right = st.columns(2)
        left.subheader("Spent per category (EUR)")
        left.bar_chart(filtered.groupby("category")["amount"].sum(), x_label="Category", y_label="EUR")
        right.subheader("Spent per month (EUR)")
        right.line_chart(filtered.set_index("date").resample("MS")["amount"].sum(), x_label="Month", y_label="EUR")

with data_tab:
    st.dataframe(filtered.sort_values("date"), hide_index=True)

# Expense entry form
with add_tab:
    with st.form("add_expense", clear_on_submit=True):
        day = st.date_input("Date", value=date.today())
        description = st.text_input("Description")
        amount = st.number_input("Amount (EUR)", min_value=0.0, step=1.0, format="%.2f")
        category = st.selectbox("Category", ["Food", "Transport", "Housing", "Entertainment", "Other"])
        submitted = st.form_submit_button("Add expense")

    if submitted:
        if not description.strip():
            st.error("Description cannot be empty")
        elif amount <= 0:
            st.error("Amount must be greater than 0")
        else:
            st.session_state.added.append({
                "date": pd.Timestamp(day),
                "category": category,
                "amount": amount,
                "description": description.strip(),
            })
            # The metrics and charts were drawn before the form, rerun so they include it
            st.rerun()
