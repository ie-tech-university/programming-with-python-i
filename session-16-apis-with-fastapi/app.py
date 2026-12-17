from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Budget API")

EXPENSES = []


class Expense(BaseModel):
    amount: float
    category: str
    description: str = ""


class ExpenseUpdate(BaseModel):
    amount: float | None = None
    category: str | None = None


def find_expense(expense_id: int) -> dict | None:
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return expense
    return None


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/expenses")
def list_expenses(category: str | None = None, min_amount: float | None = None):
    results = EXPENSES
    if category is not None:
        results = [expense for expense in results if expense["category"] == category]
    if min_amount is not None:
        results = [expense for expense in results if expense["amount"] >= min_amount]
    return results


@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@app.post("/expenses", status_code=201)
def create_expense(expense: Expense):
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")
    record = {
        "id": max((item["id"] for item in EXPENSES), default=0) + 1,
        "amount": expense.amount,
        "category": expense.category,
        "description": expense.description,
    }
    EXPENSES.append(record)
    return {"message": "Expense created", "summary": record}


@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, changes: ExpenseUpdate):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    expense.update(changes.model_dump(exclude_none=True))
    return expense


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    EXPENSES.remove(expense)
    return {"deleted": expense_id}
