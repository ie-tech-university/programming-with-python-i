# Exercise 3: Path & Query Parameters
# Run with: uv run fastapi dev app3.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException

app = FastAPI()

expenses = [
    {"id": 1, "amount": 25.50, "category": "Food", "description": "Lunch"},
    {"id": 2, "amount": 30.00, "category": "Transport", "description": "Metro"},
    {"id": 3, "amount": 8.00, "category": "Food", "description": "Coffee"},
]


# Path parameter: identifies a single expense
@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


# Query parameters: both filters are optional
@app.get("/expenses")
def list_expenses(category: str | None = None, min_amount: float | None = None):
    results = expenses
    if category is not None:
        results = [e for e in results if e["category"].lower() == category.lower()]
    if min_amount is not None:
        results = [e for e in results if e["amount"] >= min_amount]
    return results
