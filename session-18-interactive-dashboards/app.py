# Exercise 5 (capstone) - run with: uv run streamlit run app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget Dashboard", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    # the expenses file from Session 17
    df = pd.read_csv("../session-17-data-analysis/expenses.csv", parse_dates=["date"])
    return df


if "new_expenses" not in st.session_state:
    st.session_state.new_expenses = []

df = load_data()
if st.session_state.new_expenses:
    df = pd.concat([df, pd.DataFrame(st.session_state.new_expenses)], ignore_index=True)

# --- sidebar filters ---
st.sidebar.header("Filters")
all_categories = sorted(df["category"].unique())
categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
months = sorted(df["date"].dt.strftime("%Y-%m").unique())
month = st.sidebar.selectbox("Month", ["All"] + months)

filtered = df[df["category"].isin(categories)]
if month != "All":
    filtered = filtered[filtered["date"].dt.strftime("%Y-%m") == month]

# --- metrics ---
st.title("Budget Dashboard")
col1, col2, col3 = st.columns(3)
col1.metric("Total spent", f"${filtered['amount'].sum():,.2f}")
col2.metric("Transactions", len(filtered))
col3.metric("Average", f"${filtered['amount'].mean():,.2f}" if len(filtered) else "-")

# --- tabs ---
charts_tab, data_tab, add_tab = st.tabs(["Charts", "Data", "Add expense"])
with charts_tab:
    if filtered.empty:
        st.info("No expenses match the filters.")
    else:
        st.subheader("By category")
        st.bar_chart(filtered.groupby("category")["amount"].sum())
        st.subheader("By month")
        st.line_chart(filtered.groupby(filtered["date"].dt.strftime("%Y-%m"))["amount"].sum())
with data_tab:
    st.dataframe(filtered.sort_values("date"), hide_index=True)
with add_tab:
    with st.form("add_expense", clear_on_submit=True):
        date = st.date_input("Date")
        category = st.selectbox("Category", all_categories)
        description = st.text_input("Description")
        amount = st.number_input("Amount", min_value=0.0, step=1.0)
        if st.form_submit_button("Add"):
            if amount > 0 and description.strip():
                st.session_state.new_expenses.append({
                    "date": pd.to_datetime(date), "category": category,
                    "description": description.strip(), "amount": amount})
                st.rerun()
            else:
                st.error("Enter a description and an amount greater than 0.")
