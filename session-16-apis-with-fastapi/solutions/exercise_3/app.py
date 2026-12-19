from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Budget API")
expenses = []
next_id = count(1)


class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: str = ""


class ExpenseResponse(ExpenseCreate):
    id: int


@app.post("/expenses", response_model=ExpenseResponse, status_code=201)
def create_expense(expense: ExpenseCreate):
    row = expense.model_dump()
    row["id"] = next(next_id)
    expenses.append(row)
    return row


@app.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses(category: str | None = None, min_amount: float | None = None):
    result = []
    for row in expenses:
        if category is not None and row["category"] != category:
            continue
        if min_amount is not None and row["amount"] < min_amount:
            continue
        result.append(row)
    return result


@app.get("/expenses/{id}", response_model=ExpenseResponse)
def get_expense(id: int):
    for row in expenses:
        if row["id"] == id:
            return row
    raise HTTPException(status_code=404, detail="Expense not found")
