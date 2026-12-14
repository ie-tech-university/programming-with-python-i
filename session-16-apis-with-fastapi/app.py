# Session 16 - Budget API (full CRUD, Exercise 5)
# Run with: uv run fastapi dev app.py  ->  open http://127.0.0.1:8000/docs

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Budget API")


class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    description: str = ""


class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, min_length=1)
    description: str | None = None


class Expense(ExpenseCreate):
    id: int


db: dict[int, Expense] = {}
next_id = 1


def find_or_404(expense_id: int) -> Expense:
    if expense_id not in db:
        raise HTTPException(status_code=404, detail="Expense not found")
    return db[expense_id]


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/health")
def health():
    return {"status": "ok"}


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
    return find_or_404(expense_id)


@app.put("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, data: ExpenseUpdate):
    expense = find_or_404(expense_id)
    updated = expense.model_copy(update=data.model_dump(exclude_unset=True))
    db[expense_id] = updated
    return updated


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    find_or_404(expense_id)
    del db[expense_id]
