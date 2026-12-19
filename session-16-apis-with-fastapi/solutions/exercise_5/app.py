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
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    if not expense.category.strip():
        raise HTTPException(status_code=400, detail="Category cannot be blank")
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


class ExpenseUpdate(BaseModel):
    amount: float | None = None
    category: str | None = None
    description: str | None = None


@app.put("/expenses/{id}", response_model=ExpenseResponse)
def update_expense(id: int, changes: ExpenseUpdate):
    """Update only supplied fields, keeping the others unchanged."""
    row = get_expense(id)
    values = changes.model_dump(exclude_unset=True)
    if None in values.values():
        raise HTTPException(400, "Fields cannot be null")
    if "amount" in values and values["amount"] <= 0:
        raise HTTPException(400, "Amount must be positive")
    if "category" in values and not values["category"].strip():
        raise HTTPException(400, "Category cannot be blank")
    row.update(values)
    return row


@app.delete("/expenses/{id}", status_code=204)
def delete_expense(id: int):
    row = get_expense(id)
    expenses.remove(row)
