from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# --- Exercise 1: Hello FastAPI ---

# TODO: @app.get("/") -> {"message": "Hello"}
@app.get("/")
def root():
    return {"message": "Hello!"}

# TODO: @app.get("/health") -> {"status": "ok"}
@app.get("/health")
def health():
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
def list_expenses(
    category: str | None = None,
    min_amount: float | None = None,
    limit: int = 10,
):
    results = expenses
    if category is not None:
        results = [e for e in results if e.category.lower() == category.lower()]
    if min_amount is not None:
        results = [e for e in results if e.amount >= min_amount]
    return results[:limit]

@app.get("/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    for expense in expenses:
        if expense.id == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
