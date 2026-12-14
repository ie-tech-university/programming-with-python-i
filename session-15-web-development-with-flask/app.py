# Session 15 - Expense tracker in Flask (exercises 1-5 together)
# Run with: uv run app.py  ->  open http://127.0.0.1:5000

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


def find_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return expense
    return None


def next_id():
    return max((e["id"] for e in EXPENSES), default=0) + 1


# Exercise 1
@app.route("/")
def home():
    return "<h1>Welcome to the Expense Tracker!</h1><p>Go to <a href='/expenses'>/expenses</a></p>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>A small Flask app for tracking expenses (Python I, Session 15).</p>"


# Exercise 2
@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    expense = find_expense(expense_id)
    if expense is None:
        abort(404)
    return f"Expense {expense['id']}: {expense['category']} - {expense['amount']:.2f}"


# Exercise 3
@app.route("/expenses")
def show_expenses():
    return render_template("expenses.html", expenses=EXPENSES)


# Exercise 4
@app.route("/expenses/new", methods=["GET", "POST"])
def new_expense():
    if request.method == "GET":
        return render_template("new_expense.html")

    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    try:
        amount = float(request.form.get("amount", ""))
    except ValueError:
        return "Amount must be a number", 400
    if not category:
        return "Category is required", 400

    EXPENSES.append({"id": next_id(), "category": category, "amount": amount, "description": description})
    return redirect(url_for("show_expenses"))


# Exercise 5
@app.route("/api/expenses", methods=["GET"])
def api_list_expenses():
    return jsonify(EXPENSES)


@app.route("/api/expenses", methods=["POST"])
def api_create_expense():
    data = request.get_json(silent=True)
    if not data or not data.get("category"):
        return jsonify({"error": "category is required"}), 400
    try:
        amount = float(data.get("amount"))
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be a number"}), 400

    new_expense = {
        "id": next_id(),
        "category": data["category"],
        "amount": amount,
        "description": data.get("description", ""),
    }
    EXPENSES.append(new_expense)
    return jsonify(new_expense), 201


@app.route("/api/expenses/<int:expense_id>")
def api_get_expense(expense_id):
    expense = find_expense(expense_id)
    if expense is None:
        return jsonify({"error": "Expense not found"}), 404
    return jsonify(expense)


if __name__ == "__main__":
    app.run(debug=True)
