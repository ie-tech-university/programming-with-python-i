from pydantic import BaseModel


from fastapi import FastAPI, HTTPException

# TODO: GET /expenses/{id} -> 404 if not found
app = FastAPI(title="Expense error handling")
error_expenses = []

class ExpenseInput(BaseModel):
    amount: float
    category: str
    description: str = ""

@app.get("/expenses/{id}")
def get_expense(id: int):
    expense = next((row for row in error_expenses if row["id"] == id), None)
    if expense is None:
        raise HTTPException(404, "Expense not found.")
    return expense
# TODO: POST /expenses -> 400 if amount <= 0
@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseInput):
    import math
    if not math.isfinite(expense.amount) or expense.amount <= 0:
        raise HTTPException(400, "Amount must be positive and finite.")
    if not expense.category.strip():
        raise HTTPException(400, "Category must not be blank.")
    record = {**expense.model_dump(), "category": expense.category.strip(), "id": len(error_expenses) + 1}
    error_expenses.append(record)
    return record
