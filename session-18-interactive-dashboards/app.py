# Save as dashboard.py
import streamlit as st
import pandas as pd

data = {
    "date": [
        "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04",
        "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08",
        "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12",
    ],
    "grade": ["A", "B", "C", "B", "A", "C", "A", "B", "C", "A", "B", "C"],
    "amount": [1, 5, 7, 3, 4, 2, 6, 8, 5, 9, 2, 4]
}

grades_df = pd.DataFrame(data)

with st.sidebar:
    st.header("Filters")
    category = st.selectbox("Category:", ["A", "B", "C"])

    # Numeric range
    start, end = st.slider("Select a numeric range", 1, 10, (3, 7))

    # Custom/categorical range (e.g., dates, sizes, or labels)
    low_size, high_size = st.select_slider(
        "Select amount range range",
        options=[1, 2, 3]
    )

grades_filtered_df = grades_df[grades_df["category"] == category]
st.dataframe(grades_df)