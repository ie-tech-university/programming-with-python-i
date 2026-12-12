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


# TODO: Complete dashboard combining all exercises

# @st.cache_data for data loading

@st.cache_data
def load_cached_data() -> pd.DataFrame:
    """Cache the original transaction dataset."""

    return load_data()


def apply_styling() -> None:
    """Apply custom dashboard styling."""

    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1500px;
        }

        [data-testid="stMetric"] {
            border: 1px solid rgba(128, 128, 128, 0.25);
            border-radius: 12px;
            padding: 18px;
        }

        [data-testid="stMetricValue"] {
            font-size: 1.8rem;
            font-weight: 600;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid rgba(128, 128, 128, 0.2);
        }

        .dashboard-heading {
            font-size: 0.8rem;
            letter-spacing: 0.15rem;
            color: #0D9488;
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def initialize_budgets() -> None:
    """Initialize editable category budgets."""

    if "budgets" not in st.session_state:
        st.session_state.budgets = {
            "Housing": 1000.0,
            "Food": 350.0,
            "Transport": 150.0,
            "Entertainment": 200.0,
            "Shopping": 250.0,
            "Healthcare": 150.0,
            "Education": 100.0,
            "Other": 100.0
        }

    if "savings_target" not in st.session_state:
        st.session_state.savings_target = 30


def display_financial_health(df: pd.DataFrame) -> None:
    """Evaluate financial performance against a savings target."""

    st.header("Financial Health")

    metrics = calculate_metrics(df)

    income = metrics["income"]
    expenses = metrics["expenses"]
    balance = metrics["balance"]
    savings_rate = metrics["savings_rate"]

    target = st.session_state.savings_target

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Expense-to-Income Ratio",
        f"{expenses / income * 100:.1f}%"
        if income > 0 else "N/A"
    )

    col2.metric(
        "Savings Target",
        f"{target}%"
    )

    col3.metric(
        "Target Savings Amount",
        f"€{income * target / 100:,.2f}"
    )

    if income <= 0:
        st.info("Income is required to evaluate savings performance.")
        return

    target_amount = income * target / 100
    difference = balance - target_amount

    st.subheader("Savings Target Progress")

    progress = min(
        max(balance / target_amount, 0),
        1.0
    )

    st.progress(float(progress))

    if savings_rate >= target:
        st.success(
            f"Savings target achieved. "
            f"You are €{difference:,.2f} above your target."
        )

    elif balance >= 0:
        st.warning(
            f"You need to save another "
            f"€{abs(difference):,.2f} to reach your target."
        )

    else:
        st.error("Your recorded expenses exceed your income.")

    comparison = pd.DataFrame({
        "Metric": [
            "Actual Savings Rate",
            "Target Savings Rate"
        ],
        "Percentage": [
            savings_rate,
            target
        ]
    })

    st.bar_chart(
        comparison,
        x="Metric",
        y="Percentage",
        y_label="Percentage (%)",
        color="#0D9488"
    )


def display_spending_projection(df: pd.DataFrame) -> None:
    """Estimate month-end spending using recorded daily expenses."""

    st.header("Spending Projection")

    if df.empty:
        st.info("No transactions available for projections.")
        return

    latest_date = df["date"].max()
    month_start = latest_date.replace(day=1)
    days_elapsed = latest_date.day
    days_in_month = latest_date.days_in_month

    monthly_df = df[
        (df["date"] >= month_start)
        & (df["date"] <= latest_date)
    ]

    metrics = calculate_metrics(monthly_df)

    expenses = metrics["expenses"]
    income = metrics["income"]

    daily_average = expenses / days_elapsed

    projected_expenses = daily_average * days_in_month

    projected_balance = income - projected_expenses

    st.caption(
        f"Projection for {latest_date.strftime('%B %Y')} "
        f"based on records through "
        f"{latest_date.strftime('%d %B')}."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Daily Spending",
        f"€{daily_average:,.2f}"
    )

    col2.metric(
        "Projected Monthly Expenses",
        f"€{projected_expenses:,.2f}"
    )

    col3.metric(
        "Projected Balance",
        f"€{projected_balance:,.2f}"
    )

    st.progress(days_elapsed / days_in_month)

    st.caption(
        f"{days_elapsed} of {days_in_month} days elapsed"
    )

    actual_dates = pd.date_range(
        start=month_start,
        end=latest_date,
        freq="D"
    )

    daily_expenses = (
        monthly_df[monthly_df["type"] == "Expense"]
        .groupby("date")["amount"]
        .sum()
        .reindex(actual_dates, fill_value=0)
    )

    actual = pd.DataFrame({
        "Date": actual_dates,
        "Amount": daily_expenses.cumsum().values,
        "Series": "Actual Spending"
    })

    future_dates = pd.date_range(
        start=latest_date,
        periods=days_in_month - days_elapsed + 1,
        freq="D"
    )

    projected = pd.DataFrame({
        "Date": future_dates,
        "Amount": [
            expenses + daily_average * i
            for i in range(len(future_dates))
        ],
        "Series": "Projected Spending"
    })

    chart_data = pd.concat(
        [actual, projected],
        ignore_index=True
    )

    chart = (
        alt.Chart(chart_data)
        .mark_line(strokeWidth=3)
        .encode(
            x=alt.X("Date:T", title="Date"),
            y=alt.Y("Amount:Q", title="Cumulative Spending (€)"),
            color=alt.Color(
                "Series:N",
                scale=alt.Scale(
                    domain=[
                        "Actual Spending",
                        "Projected Spending"
                    ],
                    range=["#0D9488", "#E76F51"]
                )
            ),
            strokeDash="Series:N",
            tooltip=[
                alt.Tooltip("Date:T", format="%d %B"),
                alt.Tooltip("Amount:Q", format=",.2f"),
                "Series:N"
            ]
        )
        .properties(height=320)
    )

    st.altair_chart(chart, width="stretch")

    st.caption(
        "Illustrative linear projection assuming the same daily "
        "spending rate and no additional income. "
        "This is not a predictive financial model."
    )


def display_budget_manager(df: pd.DataFrame) -> None:
    """Manage monthly budgets and compare actual spending."""

    st.header("Budget Management")

    if df.empty:
        st.info("No transactions available.")
        return

    latest_date = df["date"].max()

    monthly_df = df[
        df["date"].dt.to_period("M")
        == latest_date.to_period("M")
    ]

    st.caption(
        f"Monthly budget for {latest_date.strftime('%B %Y')}"
    )

    with st.expander("Edit Category Budgets"):

        with st.form("budget_form"):

            updated_budgets = {}

            columns = st.columns(2)

            for i, (category, budget) in enumerate(
                st.session_state.budgets.items()
            ):

                with columns[i % 2]:

                    updated_budgets[category] = st.number_input(
                        f"{category} (€)",
                        min_value=0.0,
                        value=float(budget),
                        step=25.0,
                        key=f"budget_{category}"
                    )

            submitted = st.form_submit_button(
                "Save Budgets",
                width="stretch"
            )

        if submitted:
            st.session_state.budgets = updated_budgets
            st.success("Monthly budgets updated.")

    expense_df = monthly_df[
        monthly_df["type"] == "Expense"
    ]

    spending = (
        expense_df.groupby("category", as_index=False)
        .agg(spent=("amount", "sum"))
    )

    budgets = pd.DataFrame({
        "category": list(st.session_state.budgets.keys()),
        "budget": list(st.session_state.budgets.values())
    })

    # Reuse the merge technique from Session 17
    report = budgets.merge(
        spending,
        on="category",
        how="outer"
    )

    report["budget"] = report["budget"].fillna(0)
    report["spent"] = report["spent"].fillna(0)

    report["remaining"] = (
        report["budget"] - report["spent"]
    )

    report["status"] = report.apply(
        lambda row:
            "Over Budget" if row["remaining"] < 0
            else "Within Budget",
        axis=1
    )

    total_budget = report["budget"].sum()
    total_spent = report["spent"].sum()
    total_remaining = report["remaining"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Monthly Budget",
        f"€{total_budget:,.2f}"
    )

    col2.metric(
        "Total Spent",
        f"€{total_spent:,.2f}"
    )

    col3.metric(
        "Remaining Budget",
        f"€{total_remaining:,.2f}"
    )

    st.subheader("Category Budget Utilisation")

    for _, row in report.iterrows():

        budget = row["budget"]
        spent = row["spent"]

        utilisation = (
            spent / budget
            if budget > 0 else 0
        )

        left, right = st.columns([3, 1])

        left.write(f"**{row['category']}**")

        right.write(
            f"€{spent:,.2f} / €{budget:,.2f}"
        )

        progress = (
            min(utilisation, 1.0)
            if budget > 0 else float(spent > 0)
        )

        st.progress(float(progress))

        if spent > budget:
            st.caption(
                f"🔴 Over budget by €{spent - budget:,.2f}"
            )

        elif utilisation >= 0.8:
            st.caption(
                f"🟠 {utilisation:.1%} of budget used"
            )

        else:
            st.caption(
                f"🟢 €{budget - spent:,.2f} remaining"
            )

    st.subheader("Budget vs Actual Spending")

    chart_data = report.melt(
        id_vars="category",
        value_vars=["budget", "spent"],
        var_name="Measure",
        value_name="Amount"
    )

    chart = (
        alt.Chart(chart_data)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X("category:N", title="Category"),
            xOffset="Measure:N",
            y=alt.Y("Amount:Q", title="Amount (€)"),
            color=alt.Color(
                "Measure:N",
                scale=alt.Scale(
                    domain=["budget", "spent"],
                    range=["#94A3B8", "#0D9488"]
                )
            ),
            tooltip=[
                "category:N",
                "Measure:N",
                alt.Tooltip("Amount:Q", format=",.2f")
            ]
        )
        .properties(height=350)
    )

    st.altair_chart(chart, width="stretch")

    st.dataframe(
        report,
        hide_index=True,
        width="stretch",
        column_config={
            "category": "Category",
            "budget": st.column_config.NumberColumn(
                "Budget",
                format="€%.2f"
            ),
            "spent": st.column_config.NumberColumn(
                "Spent",
                format="€%.2f"
            ),
            "remaining": st.column_config.NumberColumn(
                "Remaining",
                format="€%.2f"
            ),
            "status": "Status"
        }
    )

    st.download_button(
        "Download Budget Report",
        data=report.to_csv(index=False),
        file_name="budget_report.csv",
        mime="text/csv",
        width="stretch"
    )


def main() -> None:
    """Integrate all previous exercises into one application."""

    st.set_page_config(
        page_title="Personal Finance Studio",
        page_icon="📊",
        layout="wide"
    )

    apply_styling()
    initialize_state()
    initialize_budgets()

    st.markdown(
        '<div class="dashboard-heading">'
        'PERSONAL FINANCE / ANALYTICS'
        '</div>',
        unsafe_allow_html=True
    )

    st.title("Personal Finance Studio")

    st.caption(
        "Financial intelligence, transaction management "
        "and budget planning"
    )

    # Expense entry form

    with st.expander("＋ Record New Expense"):
        display_form()

    # Cached original data + session transactions
    base_df = load_cached_data()
    df = get_transactions(base_df)

    # Sidebar filters

    filtered = apply_filters(df)

    st.sidebar.divider()

    st.sidebar.header("Financial Settings")

    st.sidebar.slider(
        "Savings Target (%)",
        min_value=5,
        max_value=80,
        step=5,
        key="savings_target"
    )

    st.sidebar.caption(
        "Transactions and budgets are stored "
        "for the current browser session."
    )

    # Metrics row with st.columns

    display_metrics(
        filtered,
        show_savings_rate=True
    )

    st.caption(
        f"Showing {len(filtered)} of {len(df)} transactions"
    )

    st.progress(len(filtered) / len(df))

    st.divider()

    # Charts tab and Data tab with st.tabs

    (
        overview,
        spending,
        cashflow,
        budgets,
        transactions,
        activity
    ) = st.tabs([
        "Overview",
        "Spending",
        "Cash Flow",
        "Budgets",
        "Transactions",
        "Session Activity"
    ])

    with overview:

        display_financial_health(filtered)

        st.divider()

        display_spending_projection(df)

    with spending:

        display_category_charts(filtered)

    with cashflow:

        start_date, end_date = st.session_state.date_range

        display_cashflow_charts(
            filtered,
            start_date,
            end_date
        )

    with budgets:

        display_budget_manager(df)

    with transactions:

        display_summary(filtered, df)

        display_export(filtered)

    with activity:

        display_session_summary()


if __name__ == "__main__":
    main()
