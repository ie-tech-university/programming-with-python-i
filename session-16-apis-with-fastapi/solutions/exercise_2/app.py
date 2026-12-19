from itertools import count

from fastapi import FastAPI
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
def list_expenses():
    return expenses
