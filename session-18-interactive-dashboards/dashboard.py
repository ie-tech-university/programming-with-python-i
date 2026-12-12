import streamlit as st
import pandas as pd


def load_data() -> pd.DataFrame:
    """Create and return the sample transaction dataset."""

    data = {
        "date": [
            "2026-12-01", "2026-12-01", "2026-12-02",
            "2026-12-04", "2026-12-05", "2026-12-06",
            "2026-12-08", "2026-12-10"
        ],
        "type": [
            "Income", "Expense", "Expense", "Expense",
            "Income", "Expense", "Expense", "Expense"
        ],
        "category": [
            "Salary", "Housing", "Food", "Transport",
            "Freelance", "Entertainment", "Food", "Shopping"
        ],
        "amount": [3000, 850, 65, 45, 500, 120, 85, 150]
    }

    df = pd.DataFrame(data)
    df["date"] = pd.to_datetime(df["date"])

    return df


def calculate_metrics(df: pd.DataFrame) -> dict:
    """Calculate financial metrics from transactions."""

    income = df[df["type"] == "Income"]["amount"].sum()
    expenses = df[df["type"] == "Expense"]["amount"].sum()
    balance = income - expenses

    savings_rate = (
        balance / income * 100
        if income > 0 else None
    )

    return {
        "income": income,
        "expenses": expenses,
        "balance": balance,
        "savings_rate": savings_rate
    }


# TODO: st.title, st.metric for income/expenses/balance

def display_metrics(
    df: pd.DataFrame,
    show_savings_rate: bool = False
) -> None:
    """Display financial metrics in columns."""

    metrics = calculate_metrics(df)

    columns = st.columns(4 if show_savings_rate else 3)

    columns[0].metric(
        "Total Income",
        f"€{metrics['income']:,.2f}"
    )

    columns[1].metric(
        "Total Expenses",
        f"€{metrics['expenses']:,.2f}"
    )

    columns[2].metric(
        "Net Balance",
        f"€{metrics['balance']:,.2f}"
    )

    if show_savings_rate:
        rate = metrics["savings_rate"]

        columns[3].metric(
            "Savings Rate",
            f"{rate:.1f}%" if rate is not None else "N/A"
        )


# TODO: st.dataframe with sample data

def display_transactions(df: pd.DataFrame) -> None:
    """Display a formatted transaction table."""

    st.subheader("Transaction History")

    if df.empty:
        st.warning("No transactions to display.")
        return

    st.dataframe(
        df,
        hide_index=True,
        width="stretch",
        column_config={
            "date": st.column_config.DateColumn(
                "Date",
                format="DD MMM YYYY"
            ),
            "type": "Transaction Type",
            "category": "Category",
            "amount": st.column_config.NumberColumn(
                "Amount (€)",
                format="€%.2f"
            )
        }
    )


def main() -> None:
    """Run the basic financial dashboard."""

    st.set_page_config(
        page_title="Personal Finance Dashboard",
        page_icon="💰",
        layout="wide"
    )

    df = load_data()

    st.title("Personal Finance Dashboard")
    st.caption("December 2026 | Financial Overview")

    display_metrics(df)
    display_transactions(df)


if __name__ == "__main__":
    main()
