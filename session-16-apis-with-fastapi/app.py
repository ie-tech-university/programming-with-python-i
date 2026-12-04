from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Budget API")

# --- Exercise 1: Hello FastAPI ---

# TODO: @app.get("/") -> {"message": "Hello"}
@app.get("/")
def root():
    return {"message": "Hello!"}

# TODO: @app.get("/health") -> {"status": "ok"}
@app.get("/health")
def health():
    return {"status": "ok"}


# --- Exercise 2: Pydantic Models ---

class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    description: str = ""

class Expense(ExpenseCreate):
    id: int

# Exercise 5: every field optional so the client can send only what changes
class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, min_length=1)
    description: str | None = None

# Exercise 6: confirmation message + summary returned on create
class ExpenseConfirmation(BaseModel):
    message: str
    expense: Expense
    summary: dict

expenses: list[Expense] = []
next_id = 1  # counter instead of len(expenses) + 1, so ids stay unique after DELETE


# --- Exercise 4: Error Handling ---

# 404: shared lookup for GET / PUT / DELETE /expenses/{id}
def find_expense(expense_id: int) -> Expense:
    for expense in expenses:
        if expense.id == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")

# 400: business rule Pydantic can't catch ("   " passes min_length=1)
def clean_category(category: str) -> str:
    category = category.strip()
    if not category:
        raise HTTPException(status_code=400, detail="Category cannot be blank")
    return category


# --- Exercise 5: Full CRUD API + Exercise 6: Validated response ---

# POST /expenses -> 201 with confirmation (422 if amount <= 0, 400 if category blank)
@app.post("/expenses", status_code=201, response_model=ExpenseConfirmation)
def create_expense(payload: ExpenseCreate):
    global next_id
    data = payload.model_dump()
    data["category"] = clean_category(data["category"])
    expense = Expense(id=next_id, **data)
    expenses.append(expense)
    next_id += 1

    category_total = sum(
        e.amount for e in expenses if e.category.lower() == expense.category.lower()
    )
    return {
        "message": f"Expense #{expense.id} of {expense.amount:.2f} recorded under {expense.category}",
        "expense": expense,
        "summary": {
            "category": expense.category,
            "amount": expense.amount,
            "category_total": round(category_total, 2),
            "total_expenses": len(expenses),
        },
    }

# Query parameters for filtering: GET /expenses?category=Food&min_amount=10
@app.get("/expenses", response_model=list[Expense])
def list_expenses(
    category: str | None = None,
    min_amount: float | None = None,
    limit: int = 10,
):
    if limit < 1:
        raise HTTPException(status_code=400, detail="Limit must be at least 1")
    results = expenses
    if category is not None:
        results = [e for e in results if e.category.lower() == category.lower()]
    if min_amount is not None:
        results = [e for e in results if e.amount >= min_amount]
    return results[:limit]

# Path parameter for single expense: GET /expenses/1
@app.get("/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    return find_expense(expense_id)

# PUT /expenses/1 -> partial update, omitted fields keep their old value
@app.put("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, payload: ExpenseUpdate):
    expense = find_expense(expense_id)
    changes = payload.model_dump(exclude_none=True)
    if not changes:
        raise HTTPException(status_code=400, detail="No fields to update")
    if "category" in changes:
        changes["category"] = clean_category(changes["category"])
    updated = expense.model_copy(update=changes)
    expenses[expenses.index(expense)] = updated
    return updated

# DELETE /expenses/1 -> 204 No Content
@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    expense = find_expense(expense_id)
    expenses.remove(expense)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
