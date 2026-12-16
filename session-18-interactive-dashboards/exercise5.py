import streamlit as st
import pandas as pd


@st.cache_data
def load_data():
    return pd.DataFrame({
        "date": ["2026-10-01", "2026-10-02", "2026-10-03"],
        "category": ["Salary", "Food", "Transport"],
        "amount": [3000.00, 45.50, 12.00],
    })


df = load_data()

categories = st.sidebar.multiselect(
    "Category", df["category"].unique(), default=list(df["category"].unique())
)
filtered = df[df["category"].isin(categories)]

income = filtered.loc[filtered["category"] == "Salary", "amount"].sum()
expenses = filtered.loc[filtered["category"] != "Salary", "amount"].sum()
c1, c2, c3 = st.columns(3)
c1.metric("Income", f"${income:,.2f}")
c2.metric("Expenses", f"${expenses:,.2f}")
c3.metric("Balance", f"${income - expenses:,.2f}")

charts, data = st.tabs(["Charts", "Data"])
with charts:
    spending = filtered[filtered["category"] != "Salary"]
    st.bar_chart(spending.groupby("category")["amount"].sum())
    st.line_chart(spending.groupby("date")["amount"].sum())
with data:
    st.dataframe(filtered)

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("add"):
    description = st.text_input("Description")
    amount = st.number_input("Amount")
    category = st.selectbox("Category", ["Food", "Transport", "Housing"])
    if st.form_submit_button("Add"):
        st.session_state.expenses.append(
            {"description": description, "amount": amount, "category": category}
        )

st.write(st.session_state.expenses)
st.write("Total:", sum(item["amount"] for item in st.session_state.expenses))
