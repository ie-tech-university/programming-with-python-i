import streamlit as st
import pandas as pd
import numpy as np
import math

from dashboard import calculate_metrics, display_metrics
from dashboard_filters import display_summary
from dashboard_charts import (
    display_category_charts,
    display_cashflow_charts,
    display_export
)
from dashboard_state import (
    initialize_state,
    get_transactions,
    display_form,
    display_session_summary
)
from dashboard_full import (
    load_cached_data,
    apply_styling,
    initialize_budgets,
    display_financial_health,
    display_spending_projection,
    display_budget_manager
)

# Example data
expenses = pd.DataFrame({
    "date": ["2026-01-01", "2026-01-05", "2026-01-12"],
    "category": ["Food", "Transport", "Food"],
    "amount": [25, 30, 15],
})


def reset_filters():
    for key in [
        "categories",
        "amount_range",
        "date_range",
        "minimum_amount",
        "transaction_type",
        "transaction_search"
    ]:
        st.session_state.pop(key, None)

    st.session_state.filter_version = (
        st.session_state.get("filter_version", 0) + 1
    )


def switch_dataset():
    previous = st.session_state.active_dataset
    selected = st.session_state.dataset_selector

    st.session_state.dataset_expenses[previous] = (
        st.session_state.expenses
    )

    st.session_state.active_dataset = selected

    st.session_state.expenses = (
        st.session_state.dataset_expenses[selected]
    )

    reset_filters()


def increment_counter():
    st.session_state.counter += 1


def reset_counter():
    st.session_state.counter = 0


def validate_transactions(df):
    required = {"date", "category", "type", "amount"}

    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    clean = df.copy()

    clean["date"] = pd.to_datetime(
        clean["date"],
        errors="coerce"
    ).dt.normalize()

    clean["amount"] = pd.to_numeric(
        clean["amount"],
        errors="coerce"
    )

    clean["category"] = (
        clean["category"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    clean["type"] = (
        clean["type"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    valid = (
        clean["date"].notna()
        & clean["amount"].notna()
        & np.isfinite(clean["amount"])
        & (clean["amount"] > 0)
        & clean["category"].notna()
        & clean["category"].ne("")
        & clean["type"].isin(["Income", "Expense"])
    ).fillna(False)

    rejected = df.loc[~valid].copy()

    clean = (
        clean.loc[valid]
        .sort_values("date")
        .reset_index(drop=True)
    )

    return clean, rejected


def display_data_quality(original, clean, rejected):
    st.header("Data Quality")

    total = len(original)
    valid = len(clean)
    invalid = len(rejected)

    quality = valid / total * 100 if total else 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Original Records", total)
    col2.metric("Valid Records", valid)
    col3.metric("Rejected Records", invalid)
    col4.metric("Validity Rate", f"{quality:.1f}%")

    st.progress(quality / 100)

    if rejected.empty:
        st.success("All records passed validation.")
    else:
        st.warning("Invalid records were excluded.")

        st.dataframe(
            rejected,
            hide_index=True,
            width="stretch"
        )

        st.download_button(
            "Download Rejected Records",
            data=rejected.to_csv(index=False),
            file_name="rejected_transactions.csv",
            mime="text/csv",
            width="stretch"
        )

    st.subheader("Validation Rules")

    st.dataframe(
        pd.DataFrame({
            "Field": [
                "Date",
                "Amount",
                "Category",
                "Transaction Type"
            ],
            "Requirement": [
                "Valid date",
                "Finite positive number",
                "Non-empty category",
                "Income or Expense"
            ]
        }),
        hide_index=True,
        width="stretch"
    )


def main():
    st.set_page_config(
        page_title="Personal Finance Studio Pro",
        page_icon="📊",
        layout="wide"
    )

    apply_styling()
    initialize_state()
    initialize_budgets()

    if "counter" not in st.session_state:
        st.session_state.counter = 0

    if "filter_version" not in st.session_state:
        st.session_state.filter_version = 0

    if "dataset_expenses" not in st.session_state:
        st.session_state.dataset_expenses = {
            "Professor's Example Data": [],
            "Full Finance Dashboard": []
        }

    if "active_dataset" not in st.session_state:
        st.session_state.active_dataset = (
            "Professor's Example Data"
        )

    st.session_state.expenses = (
        st.session_state.dataset_expenses[
            st.session_state.active_dataset
        ]
    )

    st.title("Personal Finance Studio Pro")

    st.caption(
        "Financial analytics, budgeting, transaction "
        "management and data quality"
    )

    with st.sidebar:
        st.header("Data Source")

        dataset = st.selectbox(
            "Dataset",
            [
                "Professor's Example Data",
                "Full Finance Dashboard"
            ],
            key="dataset_selector",
            on_change=switch_dataset
        )

    if dataset == "Professor's Example Data":
        base_df = expenses.copy()
        base_df["type"] = "Expense"
        base_df["date"] = pd.to_datetime(base_df["date"])
    else:
        base_df = load_cached_data()

    st.caption(f"Active dataset: {dataset}")

    with st.expander("Record New Expense"):
        display_form()

    st.session_state.dataset_expenses[dataset] = (
        st.session_state.expenses
    )

    try:
        original = get_transactions(base_df)
        df, rejected = validate_transactions(original)

    except (ValueError, TypeError, KeyError) as error:
        st.error(f"Unable to load transactions: {error}")
        st.stop()

    if df.empty:
        st.warning("No valid transactions are available.")
        display_data_quality(original, df, rejected)
        st.stop()

    if not rejected.empty:
        st.warning(
            f"{len(rejected)} invalid records were excluded."
        )

    categories = sorted(df["category"].unique())

    maximum = max(
        1.0,
        math.ceil(float(df["amount"].max()) * 100) / 100
    )

    first_date = df["date"].min().date()
    last_date = df["date"].max().date()

    version = st.session_state.filter_version

    with st.sidebar:
        st.header("Filters")

        # TODO: add category filter and slider for min amount

        selected_categories = st.multiselect(
            "Categories",
            options=categories,
            default=categories,
            key=f"categories_{version}"
        )

        minimum_amount = st.slider(
            "Minimum Amount (€)",
            min_value=0.0,
            max_value=maximum,
            value=0.0,
            step=0.01,
            key=f"minimum_amount_{version}"
        )

        lower, upper = st.slider(
            "Amount Range (€)",
            min_value=0.0,
            max_value=maximum,
            value=(0.0, maximum),
            step=0.01,
            key=f"amount_range_{version}"
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["All", "Income", "Expense"],
            key=f"transaction_type_{version}"
        )

        date_range = st.date_input(
            "Date Range",
            value=(first_date, last_date),
            min_value=first_date,
            max_value=last_date,
            key=f"date_range_{version}"
        )

        search = st.text_input(
            "Search Transactions",
            placeholder="Category or description",
            key=f"transaction_search_{version}"
        )

        st.button(
            "Reset All Filters",
            on_click=reset_filters,
            width="stretch"
        )

        st.divider()

        view = st.radio(
            "Dashboard View",
            ["Overview", "Detailed"],
            key="dashboard_view"
        )

        st.divider()

        st.header("Session Counter")

        st.metric(
            "Button Clicks",
            st.session_state.counter
        )

        st.button(
            "Increment Counter",
            on_click=increment_counter,
            width="stretch"
        )

        st.button(
            "Reset Counter",
            on_click=reset_counter,
            width="stretch"
        )

        st.caption(
            "Changing filters or datasets does not "
            "increment the counter."
        )

        st.divider()

        st.header("Financial Settings")

        st.slider(
            "Savings Target (%)",
            min_value=5,
            max_value=80,
            step=5,
            key="savings_target"
        )

    # TODO: filter the dataframe, display a metric card, and show a table of results

    if len(date_range) != 2:
        st.info("Please select a complete date range.")
        st.stop()

    start_date, end_date = date_range

    filtered = df[
        df["category"].isin(selected_categories)
        & df["amount"].between(
            max(minimum_amount, lower),
            upper
        )
        & df["date"].between(
            pd.Timestamp(start_date),
            pd.Timestamp(end_date)
        )
    ].copy()

    if transaction_type != "All":
        filtered = filtered[
            filtered["type"] == transaction_type
        ]

    if search.strip():
        search = search.strip()

        matches = filtered["category"].str.contains(
            search,
            case=False,
            regex=False,
            na=False
        )

        if "description" in filtered.columns:
            matches = matches | (
                filtered["description"]
                .astype("string")
                .str.contains(
                    search,
                    case=False,
                    regex=False,
                    na=False
                )
            )

        filtered = filtered[matches]

    display_metrics(
        filtered,
        show_savings_rate=True
    )

    metrics = calculate_metrics(filtered)

    st.subheader("Filtered Results")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Matching Transactions",
        f"{len(filtered)} / {len(df)}"
    )

    col2.metric(
        "Filtered Expense Total",
        f"€{metrics['expenses']:,.2f}"
    )

    col3.metric(
        "Excluded Transactions",
        len(df) - len(filtered)
    )

    st.progress(len(filtered) / len(df))

    if filtered.empty:
        st.warning("No transactions match your filters.")

        st.info(
            "Try selecting more categories, reducing the "
            "minimum amount, expanding the date range "
            "or clearing your search."
        )

    st.divider()

    if view == "Overview":

        if not filtered.empty:
            display_financial_health(filtered)

            st.divider()

            display_category_charts(filtered)

        st.divider()

        st.caption(
            "The spending projection uses all valid "
            "transactions from the latest recorded month."
        )

        display_spending_projection(df)

    else:

        (
            spending,
            cashflow,
            budgets,
            transactions,
            activity,
            quality
        ) = st.tabs([
            "Spending",
            "Cash Flow",
            "Budgets",
            "Transactions",
            "Session Activity",
            "Data Quality"
        ])

        with spending:
            if filtered.empty:
                st.info("No matching transactions to analyse.")
            else:
                display_category_charts(filtered)

        with cashflow:
            if filtered.empty:
                st.info("No matching cash flow records.")
            else:
                display_cashflow_charts(
                    filtered,
                    start_date,
                    end_date
                )

        with budgets:
            st.caption(
                "Monthly budgets use all valid transactions "
                "from the latest recorded month."
            )

            display_budget_manager(df)

        with transactions:
            if filtered.empty:
                st.info("No matching transactions to display.")
            else:
                display_summary(filtered, df)
                display_export(filtered)

        with activity:
            display_session_summary()

            st.session_state.dataset_expenses[dataset] = (
                st.session_state.expenses
            )

        with quality:
            display_data_quality(
                original,
                df,
                rejected
            )

    st.caption(
        "Session 18 | Interactive Dashboards with Streamlit"
    )


if __name__ == "__main__":
    main()
