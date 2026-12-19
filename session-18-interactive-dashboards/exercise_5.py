from pathlib import Path

import pandas as pd
import streamlit as st


@st.cache_data
def load_data():
    path = Path(__file__).with_name("transactions.csv")
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"]).dt.date
    return df


st.title("Budget dashboard")
df = load_data()
charts_tab, data_tab, entry_tab = st.tabs(["Charts", "Data", "Add expense"])

with entry_tab:
    if "expenses" not in st.session_state:
        st.session_state.expenses = []

    with st.form("expense_form"):
        date = st.date_input("Expense date", value=pd.Timestamp("2026-01-12").date())
        description = st.text_input("Description")
        amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)
        category = st.selectbox("Category", ["Food", "Transport", "Housing"])
        submitted = st.form_submit_button("Add expense")

    if submitted:
        if not description.strip() or amount <= 0:
            st.error("Enter a description and a positive amount.")
        else:
            st.session_state.expenses.append({
                "date": date,
                "category": category,
                "description": description.strip(),
                "amount": amount
            })
            st.success("Expense added to this session.")

if st.session_state.expenses:
    added = pd.DataFrame(st.session_state.expenses)
    df = pd.concat([df, added], ignore_index=True)

with st.sidebar:
    st.header("Filters")
    categories = st.multiselect("Categories", sorted(df["category"].unique()),
                                help="Leave empty to include all categories.")
    low, high = st.slider("Amount ($)", 0.0, float(df["amount"].max()),
                          (0.0, float(df["amount"].max())))
    dates = st.date_input("Date range", (df["date"].min(), df["date"].max()))

if len(dates) != 2:
    st.info("Select both a start date and an end date.")
    st.stop()

filtered = df[df["amount"].between(low, high) &
              df["date"].between(dates[0], dates[1])]
if categories:
    filtered = filtered[filtered["category"].isin(categories)]

st.caption(f"{dates[0]} to {dates[1]} · USD · Selected transactions only")
if filtered.empty:
    st.info("No matches. Widen the date or amount range, or clear the categories.")

income = filtered.loc[filtered["category"] == "Income", "amount"].sum()
expenses = filtered[filtered["category"] != "Income"]
spent = expenses["amount"].sum()

left, middle, right = st.columns(3)
left.metric("Income", f"${income:,.2f}")
middle.metric("Expenses", f"${spent:,.2f}")
right.metric("Balance", f"${income - spent:,.2f}")

with charts_tab:
    if expenses.empty:
        st.info("No expenses to plot.")
    else:
        by_category = expenses.groupby("category")["amount"].sum()
        by_date = expenses.groupby("date")["amount"].sum().sort_index()

        st.subheader("Expenses by category ($)")
        st.bar_chart(by_category)
        st.subheader("Daily spending ($)")
        st.line_chart(by_date)

with data_tab:
    st.dataframe(filtered, hide_index=True)
