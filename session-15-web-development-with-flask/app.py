from flask import Flask, abort, jsonify, redirect, render_template, request, url_for
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


# Exercise 1: Basic routes
@app.route("/")
def home():
    return "<h1>Welcome to the Budget App!</h1>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>A simple Flask expense tracker.</p>"


# Exercise 2: Dynamic routes
@app.route("/hello/<name>")
def greet(name):
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for e in EXPENSES:
        if e["id"] == expense_id:
            return f"{e['category']}: ${e['amount']:.2f}"
    abort(404)


# Exercise 3: Templates
@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES)


# Exercise 4: Forms and POST requests
@app.route("/expenses/new", methods=["GET", "POST"])
def add_expense():
    if request.method == "GET":
        return render_template("add.html")

    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()
    description = request.form.get("description", "").strip()

    if not category:
        return "Category is required.", 400
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number.", 400
    if amount <= 0:
        return "Amount must be positive.", 400

    EXPENSES.append(
        {
            "id": len(EXPENSES) + 1,
            "category": category,
            "amount": amount,
            "description": description,
        }
    )
    return redirect(url_for("expenses"))


# Exercise 5: JSON API
@app.route("/api/expenses")
def api_expenses():
    return jsonify(EXPENSES)


@app.route("/api/expenses", methods=["POST"])
def api_create_expense():
    data = request.get_json(silent=True) or {}
    category = str(data.get("category", "")).strip()
    amount = data.get("amount")
    description = str(data.get("description", "")).strip()

    if not category or isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
        return jsonify({"error": "category and a positive numeric amount are required"}), 400

    expense = {
        "id": len(EXPENSES) + 1,
        "category": category,
        "amount": float(amount),
        "description": description,
    }
    EXPENSES.append(expense)
    return jsonify(expense), 201


@app.route("/api/expenses/<int:expense_id>")
def api_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
