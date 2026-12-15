# app.py
from flask import Flask, render_template

app = Flask(__name__)

EXPENSES = [
    {"category": "Food", "amount": 25.50, "description": "Lunch"},
    {"category": "Transport", "amount": 30.00, "description": "Metro"},
    {"category": "Entertainment", "amount": 120.00, "description": "Concert"},
]

# TODO: Route that renders template with expenses
@app.route("/expenses")
def expense_list():
    return render_template("expenses.html", expenses=EXPENSES)
# TODO: Create templates/expenses.html with a for loop table
from pathlib import Path
template_dir = Path(app.root_path) / "templates"
template_dir.mkdir(parents=True, exist_ok=True)
(template_dir / "expenses.html").write_text("""<!doctype html>
<html lang="en"><head><title>Expenses</title></head><body>
<h1>Expenses</h1><table>
<thead><tr><th>Category</th><th>Amount</th><th>Description</th></tr></thead>
<tbody>{% for expense in expenses %}
<tr><td>{{ expense.category }}</td><td>{{ '%.2f'|format(expense.amount) }}</td>
<td>{{ expense.description }}</td></tr>
{% else %}<tr><td colspan="3">No expenses yet.</td></tr>{% endfor %}</tbody>
</table><a href="/expenses/new">Add an expense</a></body></html>
""", encoding="utf-8")


from flask import Flask, request, redirect, url_for, render_template

# TODO: @app.route("/expenses/new", methods=["GET", "POST"])
@app.route("/expenses/new", methods=["GET", "POST"])
def new_expense():
# TODO: On GET: render the form template
    if request.method == "GET":
        return render_template("expense_form.html")
# TODO: On POST: read and validate the form data (400 if invalid), append to EXPENSES, redirect
    import math
    category = request.form.get("category", "").strip()
    try:
        amount = float(request.form.get("amount", ""))
    except (ValueError, TypeError):
        return "Amount must be a number.", 400
    if not category or not math.isfinite(amount) or amount <= 0:
        return "Category and a positive, finite amount are required.", 400
    EXPENSES.append({"id": max((row.get("id", 0) for row in EXPENSES), default=0) + 1,
                     "category": category, "amount": amount,
                     "description": request.form.get("description", "").strip()})
    return redirect(url_for("expense_list"))

from pathlib import Path
template_dir = Path(app.root_path) / "templates"
template_dir.mkdir(parents=True, exist_ok=True)
(template_dir / "expense_form.html").write_text("""<!doctype html>
<html lang="en"><head><title>Add expense</title></head><body><h1>Add expense</h1>
<form method="post"><label>Category <input name="category" required></label>
<label>Amount <input name="amount" type="number" step="0.01" min="0.01" required></label>
<label>Description <input name="description"></label><button type="submit">Save</button>
</form></body></html>
""", encoding="utf-8")


from flask import Flask, jsonify, request

# TODO: GET /api/expenses -> return all as JSON
for index, expense in enumerate(EXPENSES, start=1):
    expense.setdefault("id", index)

@app.get("/api/expenses")
def api_expenses():
    return jsonify(EXPENSES)
# TODO: POST /api/expenses -> validate request.get_json(), add the expense, return it with 201
@app.post("/api/expenses")
def api_create_expense():
    import math
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Send a JSON object."), 400
    category = data.get("category")
    amount = data.get("amount")
    description = data.get("description", "")
    if (not isinstance(category, str) or not category.strip() or isinstance(amount, bool)
            or not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount <= 0
            or not isinstance(description, str)):
        return jsonify(error="Provide a category, positive amount, and text description."), 400
    new_expense = {"id": max((row["id"] for row in EXPENSES), default=0) + 1,
                   "category": category.strip(), "amount": amount, "description": description.strip()}
    EXPENSES.append(new_expense)
    return jsonify(new_expense), 201
# TODO: GET /api/expenses/<int:expense_id> -> return one or 404
@app.get("/api/expenses/<int:expense_id>")
def api_expense_detail(expense_id):
    expense = next((row for row in EXPENSES if row["id"] == expense_id), None)
    if expense is None:
        return jsonify(error="Expense not found."), 404
    return jsonify(expense)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
