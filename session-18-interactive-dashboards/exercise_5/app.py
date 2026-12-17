# TODO: Complete dashboard combining all exercises
import streamlit as st
import pandas as pd

st.title("Personal budget")
@st.cache_data
def load_data():
    df = pd.DataFrame({
        "date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-02", "2026-01-05", "2026-01-08"]),
        "category": ["Salary", "Food", "Transport", "Food", "Housing"],
        "amount": [1800, 25, 30, 15, 800]
    })
    return df
if "entries" not in st.session_state:
    st.session_state.entries = []
with st.form("expense", clear_on_submit=True):
    name = st.text_input("Description")
    amount = st.number_input("Amount ($)", min_value=0, step=1)
    category = st.selectbox("Category", ["Food", "Transport", "Housing"])
    day = st.date_input("Expense date", pd.Timestamp("2026-01-08").date())
    submitted = st.form_submit_button("Add expense")
if submitted:
    if name.strip() and amount > 0:
        st.session_state.entries.append({"date": pd.Timestamp(day), "category": category,
                                         "amount": amount, "description": name.strip()})
    else:
        st.warning("Enter a description and a positive amount.")
df = load_data()
if st.session_state.entries:
    df = pd.concat([df, pd.DataFrame(st.session_state.entries)], ignore_index=True)
options = df["category"].unique().tolist()
categories = st.sidebar.multiselect("Categories", options, default=options)
limit = st.sidebar.slider("Maximum amount ($)", 0, int(df["amount"].max()), int(df["amount"].max()))
dates = st.sidebar.date_input("Date range", (df["date"].min().date(), df["date"].max().date()))
if len(dates) != 2:
    st.info("Select both dates.")
    st.stop()
df = df[df["category"].isin(categories) & (df["amount"] <= limit)
        & df["date"].dt.date.between(*dates)]
if df.empty:
    st.info("No matches. Select more categories or widen the amount and date range.")
income = df.loc[df["category"] == "Salary", "amount"].sum()
expenses = df.loc[df["category"] != "Salary", "amount"].sum()
a, b, c = st.columns(3)
a.metric("Income", f"${income:,.2f}")
b.metric("Expenses", f"${expenses:,.2f}")
c.metric("Balance", f"${income - expenses:,.2f}")
charts, records = st.tabs(["Charts", "Data"])
with charts:
    spending = df[df["category"] != "Salary"]
    st.subheader("Expenses by category ($)")
    st.bar_chart(spending.groupby("category")["amount"].sum())
    st.subheader("Daily spending ($)")
    st.line_chart(spending.groupby("date")["amount"].sum())
with records:
    st.dataframe(df)
# @st.cache_data for data loading
# Sidebar filters
# Metrics row with st.columns
# Charts tab and Data tab with st.tabs
# Expense entry form