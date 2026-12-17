# Exercise 4: Error Handling
# Run with: uv run fastapi dev app4.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: str = ""


expenses = [
    {"id": 1, "amount": 25.50, "category": "Food", "description": "Lunch"},
]


@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseCreate):
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")
    if not expense.category.strip():
        raise HTTPException(status_code=400, detail="Category must not be blank")

    new_expense = {"id": len(expenses) + 1, **expense.model_dump()}
    expenses.append(new_expense)
    return new_expense
