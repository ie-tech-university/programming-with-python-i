# Exercise 6: Expense API with Validation
# Run with: uv run fastapi dev app6.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Expense(BaseModel):
    category: str
    amount: float = Field(gt=0)

@app.post("/expenses", status_code=201)
def create_expense(expense: Expense):
    # Field(gt=0) already rejects zero or negative amounts with a 422
    # if something is invalid, raise HTTPException(400, "...")
    category = expense.category.strip()
    if not category:
        raise HTTPException(400, "Category must not be blank")

    return {
        "message": "Expense created successfully",
        "summary": {"category": category, "amount": expense.amount},
    }
