from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Expense(BaseModel):
    category: str
    amount: float = Field(gt=0)

@app.post("/expenses", status_code=201)
def create_expense(expense: Expense):
    # TODO: validate the payload, return a message and a summary dictionary
    # if something is invalid, raise HTTPException(400, "...")
    if not expense.category.strip():
        raise HTTPException(400, "Category is required")
    return {
        "message": "Expense created",
        "summary": {"category": expense.category, "amount": expense.amount},
    }