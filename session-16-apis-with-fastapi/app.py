from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# --- Exercise 1: Hello FastAPI ---

# TODO: @app.get("/") -> {"message": "Hello"}
@app.get("/")
def root():
    return {"message": "Hello!"}

# TODO: @app.get("/health") -> {"status": "ok"}
@app.get("/health")
def root():
    return {"status": "ok"}


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    description: str = ""

class Expense(ExpenseCreate):
    id: int

expenses: list[Expense] = []

@app.post("/expenses", status_code=201, response_model=Expense)
def create_expense(payload: ExpenseCreate):
    expense = Expense(id=len(expenses) + 1, **payload.model_dump())
    expenses.append(expense)
    return expense

@app.get("/expenses", response_model=list[Expense])
def list_expenses():
    return expenses

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
