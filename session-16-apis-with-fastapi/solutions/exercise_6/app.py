from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class Expense(BaseModel):
    category: str
    amount: float = Field(gt=0)


class Confirmation(BaseModel):
    message: str
    summary: Expense


@app.post("/expenses", status_code=201, response_model=Confirmation)
def create_expense(expense: Expense):
    if not expense.category.strip():
        raise HTTPException(400, "Category cannot be blank")
    return {"message": "Expense created", "summary": expense.model_dump()}
