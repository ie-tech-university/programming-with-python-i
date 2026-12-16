import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "income": [1000, 1500, 2000],
    "expenses": [500, 750, 1000],
    "balance": [500, 750, 1000]
}
df = pd.DataFrame(data)
st.title("Personal Finance Dashboard")
st.metric("Total Income", df["income"].sum())
st.metric("Total Expenses", df["expenses"].sum())
st.metric("Total Balance", df["balance"].sum())
st.dataframe(df)

with st.sidebar:
    st.header("Filters")
    income_filter = st.slider("Income", value=(0, 3000))
    expenses_filter = st.slider("Expenses", value=(0, 2000))
    balance_filter = st.slider("Balance",value=(0, 3000))

df_filtered = df[(df["income"] >= income_filter[0]) & (df["income"] <= income_filter[1]) &
                 (df["expenses"] >= expenses_filter[0]) & (df["expenses"] <= expenses_filter[1]) &
                 (df["balance"] >= balance_filter[0]) & (df["balance"] <= balance_filter[1])]

st.subheader("Filtered Data")
st.dataframe(df_filtered)
# data = {
#     "date": ["2023-01-01", "2023-01-02", "2023-01-03"],
#     "category": ["A", "B", "C"],
#     "grade": [1, 5, 7]
# }

# grades_df = pd.DataFrame(data)

# with st.sidebar:
#     st.header("Filters")
#     category = st.multiselect("Category:", ["A","B", "C"], default=["A","B", "C"])

# grades_filtered = grades_df[grades_df["category"].isin(category)]
# st.dataframe(grades_filtered)



# st.title("Dashboard")
# st.write("Hello, World!")
# st.metric("Selected Grade", selected_grade)

# date = st.date_input("Select Date", pd.to_datetime(grades_df["date"].max()))

# st.line_chart(grades_df.groupby("date")["grade"].sum())
# st.bar_chart(grades_df.groupby("category")["grade"].sum())

# totals = grades_df.groupby("category")["grade"].sum()
# fig, ax = plt.subplots()
# ax.bar(totals.index, totals.values)
# ax.set_ylabel("Grades")
# st.pyplot(fig)
