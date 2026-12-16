import streamlit as st
import pandas as pd

# TODO: Complete dashboard combining all exercises
st.title("Budget Dashboard (Capstone)")

# @st.cache_data for data loading
@st.cache_data
def load_data():
    data = pd.DataFrame({
        "date": ["2026-01-05", "2026-01-12", "2026-01-20", "2026-02-03",
                 "2026-02-15", "2026-02-28", "2026-03-10", "2026-03-22"],
        "category": ["Food", "Transport", "Food", "Housing", "Food", "Entertainment", "Transport", "Housing"],
        "amount": [45.0, 30.0, 62.5, 800.0, 38.0, 120.0, 55.0, 800.0],
        "description": ["Groceries", "Metro", "Restaurant", "Rent", "Groceries", "Concert", "Taxi", "Rent"],
    })
    data["date"] = pd.to_datetime(data["date"])
    return data

if "added" not in st.session_state:
    st.session_state.added = []
data = pd.concat([load_data(), pd.DataFrame(st.session_state.added)], ignore_index=True)

# Sidebar filters
cats = sorted(data["category"].unique())
chosen = st.sidebar.multiselect("Categories", cats, default=cats, key="cap_categories")
min_amt = st.sidebar.slider("Minimum amount ($)", 0.0, float(data["amount"].max()), 0.0, key="cap_min_amount")
view = data[data["category"].isin(chosen) & (data["amount"] >= min_amt)]

# Metrics row with st.columns
budget_income = 3000.0
m1, m2, m3 = st.columns(3)
m1.metric("Income ($)", f"{budget_income:,.2f}")
m2.metric("Filtered expenses ($)", f"{view['amount'].sum():,.2f}")
m3.metric("Balance ($)", f"{budget_income - view['amount'].sum():,.2f}")

# Charts tab and Data tab with st.tabs
charts_tab, data_tab = st.tabs(["Charts", "Data"])
with charts_tab:
    if view.empty:
        st.info("No expenses match the filters. Pick more categories or lower the minimum amount.")
    else:
        st.bar_chart(view.groupby("category")["amount"].sum())
        st.line_chart(view.groupby("date")["amount"].sum())
with data_tab:
    st.dataframe(view)

# Expense entry form
with st.form("capstone_form", clear_on_submit=True):
    new_date = st.date_input("Date", key="cap_date")
    new_desc = st.text_input("Description", key="cap_desc")
    new_amount = st.number_input("Amount ($)", min_value=0.0, step=1.0, key="cap_amount")
    new_cat = st.selectbox("Category", ["Food", "Transport", "Housing", "Entertainment"], key="cap_category")
    if st.form_submit_button("Add expense"):
        if new_desc.strip() and new_amount > 0:
            st.session_state.added.append({"date": pd.Timestamp(new_date), "category": new_cat,
                                           "amount": new_amount, "description": new_desc.strip()})
            st.rerun()
        else:
            st.error("Enter a description and an amount above 0")
