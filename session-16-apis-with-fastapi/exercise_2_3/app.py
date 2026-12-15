from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# TODO: ExpenseCreate(BaseModel) with amount, category, description
from pydantic import Field

class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0, allow_inf_nan=False)
    category: str = Field(min_length=1)
    description: str = ""

class ExpenseRecord(ExpenseCreate):
    id: int
# TODO: In-memory list storage
expenses = []
next_expense_id = 1
# TODO: POST /expenses (create) and GET /expenses (list)
@app.post("/expenses", status_code=201, response_model=ExpenseRecord)
def create_expense(expense: ExpenseCreate):
    global next_expense_id
    from fastapi import HTTPException
    if not expense.category.strip():
        raise HTTPException(400, "Category must not be blank.")
    record = {**expense.model_dump(), "category": expense.category.strip(), "id": next_expense_id}
    next_expense_id += 1
    expenses.append(record)
    return record

@app.get("/expenses", response_model=list[ExpenseRecord])
def list_expenses(category: str | None = None, min_amount: float = 0):
    if "filter_expenses" in globals():
        return filter_expenses(expenses, category, min_amount)
    return expenses


# TODO: Path parameter for single expense
from fastapi import HTTPException

@app.get("/expenses/{id}", response_model=ExpenseRecord)
def get_expense(id: int):
    expense = next((row for row in expenses if row["id"] == id), None)
    if expense is None:
        raise HTTPException(404, "Expense not found.")
    return expense
# TODO: Query parameters for filtering
def filter_expenses(rows, category=None, min_amount=0):
    return [row for row in rows
            if (category is None or row["category"].casefold() == category.casefold())
            and row["amount"] >= min_amount]
