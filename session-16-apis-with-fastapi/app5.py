# Exercise 5: Full CRUD API
# Run with: uv run fastapi dev app5.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Budget API")

# Full CRUD implementation
# GET /expenses  POST /expenses  GET /expenses/{id}
# PUT /expenses/{id}  DELETE /expenses/{id}


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    description: str = ""


# Every field is optional, so a client can change only part of an expense
class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, min_length=1)
    description: str | None = None


class ExpenseResponse(ExpenseCreate):
    id: int


expenses = []
next_id = 1  # only goes up, so an id is never reused after a delete


def find_expense(expense_id: int) -> dict:
    """Return the expense with this id, or answer 404."""
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


@app.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses():
    return expenses


@app.post("/expenses", response_model=ExpenseResponse, status_code=201)
def create_expense(expense: ExpenseCreate):
    global next_id
    new_expense = {"id": next_id, **expense.model_dump()}
    expenses.append(new_expense)
    next_id += 1
    return new_expense


@app.get("/expenses/{expense_id}", response_model=ExpenseResponse)
def get_expense(expense_id: int):
    return find_expense(expense_id)


@app.put("/expenses/{expense_id}", response_model=ExpenseResponse)
def update_expense(expense_id: int, changes: ExpenseUpdate):
    expense = find_expense(expense_id)
    # exclude_none keeps the current value of any field the client left out
    expense.update(changes.model_dump(exclude_none=True))
    return expense


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    expenses.remove(find_expense(expense_id))
