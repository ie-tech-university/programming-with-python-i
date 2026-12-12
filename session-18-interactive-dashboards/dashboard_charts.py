import streamlit as st
import pandas as pd
import altair as alt

from dashboard import (
    load_data,
    calculate_metrics,
    display_metrics
)

from dashboard_filters import (
    apply_filters,
    display_summary
)


# TODO: st.bar_chart or matplotlib bar chart

def display_category_charts(df: pd.DataFrame) -> None:
    """Display expense breakdowns and category visualisations."""

    st.header("Spending Analysis")

    expense_df = df[df["type"] == "Expense"].copy()

    if expense_df.empty:
        st.info("No expenses in the selected transactions.")
        return

    # Aggregate expenses by category
    category_summary = (
        expense_df.groupby("category", as_index=False)
        .agg(
            total=("amount", "sum"),
            transactions=("amount", "count"),
            average=("amount", "mean")
        )
        .sort_values("total", ascending=False)
    )

    total_expenses = expense_df["amount"].sum()

    category_summary["share"] = (
        category_summary["total"] / total_expenses * 100
    )

    largest = category_summary.iloc[0]

    # Spending metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Largest Expense Category",
        largest["category"]
    )

    col2.metric(
        "Category Spending",
        f"€{largest['total']:,.2f}"
    )

    col3.metric(
        "Average Expense",
        f"€{expense_df['amount'].mean():,.2f}"
    )

    left, right = st.columns(2)

    # Category bar chart
    with left:
        st.subheader("Expenses by Category")

        st.bar_chart(
            category_summary,
            x="category",
            y="total",
            x_label="Category",
            y_label="Expenses (€)",
            color="#0D9488"
        )

    # Interactive donut chart
    with right:
        st.subheader("Spending Distribution")

        donut = (
            alt.Chart(category_summary)
            .mark_arc(
                innerRadius=65,
                outerRadius=110
            )
            .encode(
                theta=alt.Theta("total:Q"),
                color=alt.Color(
                    "category:N",
                    legend=alt.Legend(title="Category"),
                    scale=alt.Scale(scheme="tableau10")
                ),
                tooltip=[
                    alt.Tooltip(
                        "category:N",
                        title="Category"
                    ),
                    alt.Tooltip(
                        "total:Q",
                        title="Expenses (€)",
                        format=",.2f"
                    ),
                    alt.Tooltip(
                        "share:Q",
                        title="Share (%)",
                        format=".1f"
                    )
                ]
            )
            .properties(height=320)
        )

        st.altair_chart(donut, width="stretch")

    # Detailed category breakdown
    st.subheader("Category Breakdown")

    st.dataframe(
        category_summary,
        hide_index=True,
        width="stretch",
        column_config={
            "category": "Category",
            "total": st.column_config.NumberColumn(
                "Total Expenses",
                format="€%.2f"
            ),
            "transactions": "Transactions",
            "average": st.column_config.NumberColumn(
                "Average Expense",
                format="€%.2f"
            ),
            "share": st.column_config.ProgressColumn(
                "Share of Spending",
                min_value=0,
                max_value=100,
                format="%.1f%%"
            )
        }
    )


# TODO: st.line_chart for time series

def display_cashflow_charts(
    df: pd.DataFrame,
    start_date=None,
    end_date=None
) -> None:
    """Display daily and cumulative financial performance."""

    st.header("Financial Performance Over Time")

    if df.empty:
        st.info("No transactions available.")
        return

    if start_date is None:
        start_date = df["date"].min()

    if end_date is None:
        end_date = df["date"].max()

    # Create a continuous date range
    all_dates = pd.date_range(
        start=start_date,
        end=end_date,
        freq="D"
    )

    expense_df = df[df["type"] == "Expense"]
    income_df = df[df["type"] == "Income"]

    # Aggregate daily expenses
    daily_expenses = (
        expense_df.groupby("date")["amount"]
        .sum()
        .reindex(all_dates, fill_value=0)
        .rename("Daily Expenses")
    )

    # Aggregate daily income
    daily_income = (
        income_df.groupby("date")["amount"]
        .sum()
        .reindex(all_dates, fill_value=0)
    )

    # Combine daily financial activity
    cashflow = pd.DataFrame({
        "Income": daily_income,
        "Expenses": daily_expenses
    })

    cashflow.index.name = "Date"

    cashflow["Net Cash Flow"] = (
        cashflow["Income"] - cashflow["Expenses"]
    )

    cashflow["Cumulative Balance"] = (
        cashflow["Net Cash Flow"].cumsum()
    )

    cashflow["Cumulative Spending"] = (
        cashflow["Expenses"].cumsum()
    )

    # Daily spending line chart
    st.subheader("Daily Spending")

    st.line_chart(
        daily_expenses,
        x_label="Date",
        y_label="Expenses (€)",
        color="#E76F51"
    )

    # Income versus expenses
    st.subheader("Daily Income vs Expenses")

    st.bar_chart(
        cashflow[["Income", "Expenses"]],
        stack=False,
        color=["#0D9488", "#E76F51"],
        x_label="Date",
        y_label="Amount (€)"
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Cumulative Cash Flow")

        st.line_chart(
            cashflow["Cumulative Balance"],
            color="#0D9488",
            x_label="Date",
            y_label="Balance (€)"
        )

    with right:
        st.subheader("Cumulative Spending")

        st.line_chart(
            cashflow["Cumulative Spending"],
            color="#E76F51",
            x_label="Date",
            y_label="Total Expenses (€)"
        )

    st.caption(
        "Cumulative cash flow starts from zero "
        "and includes only the selected transactions."
    )

    # Daily financial table
    st.subheader("Daily Financial Summary")

    st.dataframe(
        cashflow,
        width="stretch",
        column_config={
            column: st.column_config.NumberColumn(
                column,
                format="€%.2f"
            )
            for column in cashflow.columns
        }
    )


def display_export(df: pd.DataFrame) -> None:
    """Allow the user to download filtered transactions."""

    st.download_button(
        "Download Filtered Transactions",
        data=df.to_csv(index=False),
        file_name="transactions.csv",
        mime="text/csv",
        width="stretch"
    )


def main() -> None:
    """Run the financial analytics dashboard."""

    st.set_page_config(
        page_title="Personal Finance Analytics",
        page_icon="📊",
        layout="wide"
    )

    # Reuse Exercises 1 and 2
    df = load_data()
    filtered = apply_filters(df)

    st.title("Personal Finance Analytics")
    st.caption(
        "Financial performance, spending patterns and cash flow"
    )

    display_metrics(
        filtered,
        show_savings_rate=True
    )

    st.caption(
        f"Showing {len(filtered)} of {len(df)} transactions"
    )

    st.progress(len(filtered) / len(df))

    if filtered.empty:
        st.warning("No transactions match your filters.")
        st.stop()

    # Dashboard navigation
    overview, cashflow, transactions = st.tabs([
        "Spending Overview",
        "Cash Flow",
        "Transactions"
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


if __name__ == "__main__":
    main()
