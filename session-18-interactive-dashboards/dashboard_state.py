import streamlit as st
import pandas as pd
from datetime import date

from dashboard import (
    load_data,
    display_metrics
)

from dashboard_filters import (
    apply_filters,
    display_summary
)

from dashboard_charts import (
    display_category_charts,
    display_cashflow_charts,
    display_export
)


# TODO: st.session_state for expenses list

def initialize_state() -> None:
    """Initialize the expense list once per session."""

    if "expenses" not in st.session_state:
        st.session_state.expenses = []


def get_transactions(base_df: pd.DataFrame) -> pd.DataFrame:
    """Combine original transactions with newly added expenses."""

    if not st.session_state.expenses:
        return base_df.copy()

    new_expenses = pd.DataFrame(
        st.session_state.expenses
    )

    new_expenses["date"] = pd.to_datetime(
        new_expenses["date"]
    )

    return pd.concat(
        [base_df, new_expenses],
        ignore_index=True
    ).sort_values("date").reset_index(drop=True)


# TODO: Form with st.text_input, st.number_input, st.selectbox

def display_form() -> None:
    """Display an interactive expense entry form."""

    st.subheader("Add New Expense")
    st.caption("Record an expense in your financial dashboard.")

    with st.form("expense_form", clear_on_submit=True):

        description = st.text_input(
            "Description",
            placeholder="e.g. Weekly groceries"
        )

        col1, col2 = st.columns(2)

        with col1:
            amount = st.number_input(
                "Amount (€)",
                min_value=0.0,
                value=0.0,
                step=0.50,
                format="%.2f"
            )

            category = st.selectbox(
                "Category",
                [
                    "Food",
                    "Housing",
                    "Transport",
                    "Entertainment",
                    "Shopping",
                    "Healthcare",
                    "Education",
                    "Other"
                ]
            )

        with col2:
            expense_date = st.date_input(
                "Transaction Date",
                value=date.today()
            )

        submitted = st.form_submit_button(
            "Add Expense",
            type="primary",
            width="stretch"
        )

    # TODO: On submit, append to session_state

    if submitted:

        if not description.strip():
            st.error("Please enter a description.")

        elif amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            expense = {
                "date": pd.Timestamp(expense_date),
                "type": "Expense",
                "category": category,
                "amount": amount,
                "description": description.strip()
            }

            st.session_state.expenses.append(expense)

            st.session_state.expense_message = (
                f"Added {description.strip()} "
                f"for €{amount:,.2f}."
            )

            # Reset filters to include the new transaction
            for key in [
                "categories",
                "amount_range",
                "date_range"
            ]:
                st.session_state.pop(key, None)

            st.rerun()

    if "expense_message" in st.session_state:
        st.success(
            st.session_state.pop("expense_message")
        )


# TODO: Display running total

def display_session_summary() -> None:
    """Display expenses added during the current session."""

    st.subheader("Session Activity")

    expenses = st.session_state.expenses

    total = sum(
        expense["amount"]
        for expense in expenses
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "New Expenses",
        len(expenses)
    )

    col2.metric(
        "Additional Spending",
        f"€{total:,.2f}"
    )

    col3.metric(
        "Average New Expense",
        f"€{total / len(expenses):,.2f}"
        if expenses else "€0.00"
    )

    if not expenses:
        st.info("No expenses added during this session.")
        return

    session_df = pd.DataFrame(expenses)

    st.dataframe(
        session_df,
        hide_index=True,
        width="stretch",
        column_config={
            "date": st.column_config.DateColumn(
                "Date",
                format="DD MMM YYYY"
            ),
            "amount": st.column_config.NumberColumn(
                "Amount (€)",
                format="€%.2f"
            )
        }
    )

    def undo_last_expense():
        st.session_state.expenses.pop()

        for key in [
            "categories",
            "amount_range",
            "date_range"
        ]:
            st.session_state.pop(key, None)

    def clear_expenses():
        st.session_state.expenses = []

        for key in [
            "categories",
            "amount_range",
            "date_range"
        ]:
            st.session_state.pop(key, None)

    left, right = st.columns(2)

    with left:
        st.button(
            "Undo Last Expense",
            on_click=undo_last_expense,
            width="stretch"
        )

    with right:
        st.button(
            "Clear Session Expenses",
            on_click=clear_expenses,
            width="stretch"
        )


def main() -> None:
    """Run the interactive expense management dashboard."""

    st.set_page_config(
        page_title="Personal Finance Manager",
        page_icon="💰",
        layout="wide"
    )

    initialize_state()

    st.title("Personal Finance Manager")
    st.caption(
        "Track, analyse and manage your financial transactions"
    )

    # Process the form before creating filter widgets
    with st.expander("Add a Transaction", expanded=True):
        display_form()

    base_df = load_data()
    df = get_transactions(base_df)

    filtered = apply_filters(df)

    display_metrics(
        filtered,
        show_savings_rate=True
    )

    st.divider()

    overview, cashflow, transactions, activity = st.tabs([
        "Spending Overview",
        "Cash Flow",
        "Transactions",
        "Session Activity"
    ])

    with overview:
        display_category_charts(filtered)

    with cashflow:
        start_date, end_date = st.session_state.date_range

        display_cashflow_charts(
            filtered,
            start_date,
            end_date
        )

    with transactions:
        display_summary(filtered, df)
        display_export(filtered)

    with activity:
        display_session_summary()


if __name__ == "__main__":
    main()
