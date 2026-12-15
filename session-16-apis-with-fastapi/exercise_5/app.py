from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Budget API")

# TODO: Full CRUD implementation
from pydantic import Field

class ExpenseCreate(BaseModel):
    amount: float = Field(gt=0, allow_inf_nan=False)
    category: str = Field(min_length=1)
    description: str = ""

class ExpenseUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0, allow_inf_nan=False)
    category: str | None = Field(default=None, min_length=1)
    description: str | None = None

class ExpenseRecord(ExpenseCreate):
    id: int

crud_expenses = {}
next_crud_id = 1

@app.get("/expenses", response_model=list[ExpenseRecord])
def list_expenses():
    return list(crud_expenses.values())

@app.post("/expenses", status_code=201, response_model=ExpenseRecord)
def create_expense(expense: ExpenseCreate):
    global next_crud_id
    if not expense.category.strip():
        raise HTTPException(400, "Category must not be blank.")
    record = {**expense.model_dump(), "category": expense.category.strip(), "id": next_crud_id}
    crud_expenses[next_crud_id] = record
    next_crud_id += 1
    return record

@app.get("/expenses/{id}", response_model=ExpenseRecord)
def get_expense(id: int):
    if id not in crud_expenses:
        raise HTTPException(404, "Expense not found.")
    return crud_expenses[id]

@app.put("/expenses/{id}", response_model=ExpenseRecord)
def update_expense(id: int, expense: ExpenseUpdate):
    if id not in crud_expenses:
        raise HTTPException(404, "Expense not found.")
    changes = expense.model_dump(exclude_unset=True)
    if any(value is None for value in changes.values()):
        raise HTTPException(400, "Updated fields cannot be null.")
    if "category" in changes:
        if not changes["category"].strip():
            raise HTTPException(400, "Category must not be blank.")
        changes["category"] = changes["category"].strip()
    crud_expenses[id].update(changes)
    return crud_expenses[id]

@app.delete("/expenses/{id}", status_code=204)
def delete_expense(id: int):
    from fastapi import Response
    if id not in crud_expenses:
        raise HTTPException(404, "Expense not found.")
    del crud_expenses[id]
    return Response(status_code=204)
# GET /expenses  POST /expenses  GET /expenses/{id}
# PUT /expenses/{id}  DELETE /expenses/{id}