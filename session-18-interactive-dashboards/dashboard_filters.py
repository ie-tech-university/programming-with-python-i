import streamlit as st
import pandas as pd

from dashboard import (
    load_data,
    calculate_metrics,
    display_metrics,
    display_transactions
)


# TODO: st.sidebar filters

def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Create sidebar widgets and return filtered transactions."""

    categories = sorted(df["category"].unique())
    maximum = max(1, int(df["amount"].max()))
    first_date = df["date"].min().date()
    last_date = df["date"].max().date()

    st.sidebar.title("Transaction Filters")
    st.sidebar.caption("Customise your financial overview")

    def reset_filters():
        st.session_state.categories = categories
        st.session_state.amount_range = (0, maximum)
        st.session_state.date_range = (first_date, last_date)

    selected_categories = st.sidebar.multiselect(
        "Categories",
        options=categories,
        default=categories,
        key="categories"
    )

    min_amount, max_amount = st.sidebar.slider(
        "Amount range (€)",
        min_value=0,
        max_value=maximum,
        value=(0, maximum),
        key="amount_range"
    )

    date_range = st.sidebar.date_input(
        "Date range",
        value=(first_date, last_date),
        min_value=first_date,
        max_value=last_date,
        key="date_range"
    )

    st.sidebar.button(
        "Reset Filters",
        on_click=reset_filters,
        width="stretch"
    )

    if len(date_range) != 2:
        st.info("Please select a start and end date.")
        st.stop()

    start_date, end_date = date_range

    # TODO: Filter df based on selections

    filtered = df[
        (df["category"].isin(selected_categories))
        & (df["amount"].between(min_amount, max_amount))
        & (df["date"].between(
            pd.Timestamp(start_date),
            pd.Timestamp(end_date)
        ))
    ].copy()

    return filtered


# TODO: Display filtered data and summary

def display_summary(
    filtered: pd.DataFrame,
    original: pd.DataFrame
) -> None:
    """Display additional statistics for filtered transactions."""

    st.caption(
        f"Showing {len(filtered)} of {len(original)} transactions"
    )

    proportion = (
        len(filtered) / len(original)
        if len(original) > 0 else 0
    )

    st.progress(proportion)

    display_transactions(filtered)

    if filtered.empty:
        return

    st.subheader("Transaction Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Transactions",
        len(filtered)
    )

    col2.metric(
        "Average Transaction",
        f"€{filtered['amount'].mean():,.2f}"
    )

    col3.metric(
        "Largest Transaction",
        f"€{filtered['amount'].max():,.2f}"
    )

    metrics = calculate_metrics(filtered)
    balance = metrics["balance"]

    if balance < 0:
        st.warning(
            "Expenses exceed income within the selected filters."
        )

    elif balance > 0:
        st.success(
            "Income exceeds expenses within the selected filters."
        )

    else:
        st.info("Income and expenses are balanced.")


def main() -> None:
    """Run the interactive financial dashboard."""

    st.set_page_config(
        page_title="Interactive Finance Dashboard",
        page_icon="💰",
        layout="wide"
    )

    df = load_data()

    filtered = apply_filters(df)

    st.title("Personal Finance Dashboard")
    st.caption("December 2026 | Interactive Financial Overview")

    st.subheader("Financial Summary")

    display_metrics(
        filtered,
        show_savings_rate=True
    )

    st.divider()

    display_summary(filtered, df)


if __name__ == "__main__":
    main()
