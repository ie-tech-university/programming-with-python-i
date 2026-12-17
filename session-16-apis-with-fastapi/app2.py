# Exercise 2: Pydantic Models
# Run with: uv run fastapi dev app2.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# What the client sends
class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: str = ""


# What the server returns: the same fields plus the generated id
class ExpenseResponse(ExpenseCreate):
    id: int


# In-memory storage: the data is lost when the server restarts
expenses = []


@app.post("/expenses", response_model=ExpenseResponse, status_code=201)
def create_expense(expense: ExpenseCreate):
    new_expense = {"id": len(expenses) + 1, **expense.model_dump()}
    expenses.append(new_expense)
    return new_expense


@app.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses():
    return expenses
