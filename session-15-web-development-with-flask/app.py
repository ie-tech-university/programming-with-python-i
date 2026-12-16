# Save as app.py and run with: uv run app.py

from flask import Flask, abort, render_template, request, redirect, url_for, jsonify
from markupsafe import escape

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]

app = Flask(__name__)

# TODO: @app.route("/") -> return welcome HTML

@app.route("/")
def home():
    return "<h1>Welcome</h1>"

# TODO: @app.route("/about") -> return about info

@app.route("/about")
def about():
    return "<h1>about information</h1>"


# TODO: @app.route("/hello/<name>") -> greeting (escape the name)
@app.route("/hello/<name>")
def greeting(name):
    return f"<h1>Hello {escape(name)}</h1>"
    
# TODO: @app.route("/expenses/<int:expense_id>") -> the matching expense, or 404

@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for e in EXPENSES:
        if e["id"] == expense_id:
            return f"{e['id']}: {e['category']}: {e['amount']}"
        
    abort(404)
    
    
EXPENSES2 = [
    {"category": "Food", "amount": 25.50, "description": "Lunch"},
    {"category": "Transport", "amount": 30.00, "description": "Metro"},
    {"category": "Entertainment", "amount": 120.00, "description": "Concert"},
]

# TODO: Route that renders template with expenses
@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES2)
# TODO: Create templates/expenses.html with a for loop table



# TODO: @app.route("/expenses/new", methods=["GET", "POST"])
@app.route("/expenses/new", methods=["GET", "POST"])
def add_expense():
    # TODO: On GET: render the form template
    if request.method == "GET":
        return render_template("add.html")
    # TODO: On POST: read and validate the form data (400 if invalid), append to EXPENSES, redirect
    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()
    
    if not category:
        return "Category is required.",400
    
    try:
        amount = float(amount_text)
    except (ValueError, TypeError):
        return "Amount must be a number.", 400
    
    
    EXPENSES2.append({"id": len(EXPENSES2) + 1,
                     "category": category, "amount": amount})
    
    return redirect(url_for("expenses"))

# TODO: GET /api/expenses -> return all as JSON
@app.route("/api/expenses")
def api_expenses():
    return jsonify(EXPENSES)

# TODO: POST /api/expenses -> validate request.get_json(), add the expense, return it with 201
@app.route("/api/expenses", methods=["POST"])
def api_create_expense():
    data = request.get_json(silent=True) or {}
    category = data.get("category")
    amount = data.get("amount")
    if not category or not isinstance(amount, (int, float)):
        error = "category and a numeric amount are required"
        return jsonify({"error": error}), 400
    expense = {"id": len(EXPENSES) + 1,
               "category": category, "amount": amount}
    EXPENSES.append(expense)
    return jsonify(expense), 201
    

# TODO: GET /api/expenses/<int:expense_id> -> return one or 404
@app.route("/api/expenses/<int:expense_id>")
def api_expense(expense_id):
    for e in EXPENSES:
        if e["id"] == expense_id:
            return jsonify(e)
        
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5001)