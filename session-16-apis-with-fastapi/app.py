# Session 16: Budget API (Exercises 1-5 together)
# Run with: uv run fastapi dev app.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Budget API")


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    description: str = ""


# every field is optional so a PUT can change just one of them
class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, min_length=1)
    description: str | None = None


class Expense(ExpenseCreate):
    id: int


db: dict[int, Expense] = {}
next_id = 1


def find_expense(expense_id: int) -> Expense:
    if expense_id not in db:
        raise HTTPException(status_code=404, detail=f"Expense {expense_id} not found")
    return db[expense_id]


# Exercise 1
@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/health")
def health():
    return {"status": "ok"}


# Exercises 2, 3 and 5
@app.get("/expenses", response_model=list[Expense])
def list_expenses(category: str | None = None, min_amount: float = 0):
    result = list(db.values())
    if category:
        result = [e for e in result if e.category.lower() == category.lower()]
    return [e for e in result if e.amount >= min_amount]


@app.post("/expenses", response_model=Expense, status_code=201)
def create_expense(data: ExpenseCreate):
    global next_id
    if not data.category.strip():
        raise HTTPException(status_code=400, detail="Category cannot be empty")
    expense = Expense(id=next_id, **data.model_dump())
    db[next_id] = expense
    next_id += 1
    return expense


@app.get("/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    return find_expense(expense_id)


@app.put("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, data: ExpenseUpdate):
    expense = find_expense(expense_id)
    changes = data.model_dump(exclude_unset=True)
    updated = expense.model_copy(update=changes)
    db[expense_id] = updated
    return updated


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    find_expense(expense_id)
    del db[expense_id]
    return {"message": f"Expense {expense_id} deleted"}
