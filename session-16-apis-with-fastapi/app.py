from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Budget API")


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str
    description: str = ""


class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    category: str | None = None
    description: str | None = None


expenses: list[dict] = [
    {"id": 1, "amount": 25.5, "category": "Food", "description": "Lunch"}
]


def find_expense(expense_id: int) -> dict | None:
    return next((expense for expense in expenses if expense["id"] == expense_id), None)


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/expenses")
def list_expenses(category: str | None = None, min_amount: float = 0):
    return [
        expense for expense in expenses
        if (category is None or expense["category"].lower() == category.lower())
        and expense["amount"] >= min_amount
    ]


@app.post("/expenses", status_code=201)
def create_expense(expense: ExpenseCreate):
    record = {"id": max((item["id"] for item in expenses), default=0) + 1, **expense.model_dump()}
    expenses.append(record)
    return record


@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, changes: ExpenseUpdate):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    expense.update(changes.model_dump(exclude_none=True))
    return expense


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expense = find_expense(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    expenses.remove(expense)
    return {"deleted": expense_id}
