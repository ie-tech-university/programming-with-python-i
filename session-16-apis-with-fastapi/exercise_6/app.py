from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Expense(BaseModel):
    category: str
    amount: float = Field(gt=0)

@app.post("/expenses", status_code=201)
def create_expense(expense: Expense):
    # TODO: validate the payload, return a message and a summary dictionary
    import math
    category = expense.category.strip()
    if not category:
        raise HTTPException(400, "Category must not be blank.")
    if not math.isfinite(expense.amount):
        raise HTTPException(400, "Amount must be finite.")
    return {"message": "Expense recorded successfully.",
            "summary": {"category": category, "amount": expense.amount}}
    # if something is invalid, raise HTTPException(400, "...")
    pass
