# Session 15: all the routes from Exercises 1-5 in one app
# Run with: uv run app.py   then open http://127.0.0.1:5000

from flask import Flask, abort, jsonify, redirect, render_template, request, url_for
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


def next_id():
    return max((e["id"] for e in EXPENSES), default=0) + 1


# Exercise 1
@app.route("/")
def home():
    return ("<h1>Welcome to my Budget App!</h1>"
            "<p>Track where your money goes.</p>"
            '<p><a href="/expenses">See all expenses</a> | <a href="/about">About</a></p>')


@app.route("/about")
def about():
    return "<h1>About</h1><p>A small Flask app built for Session 15.</p>"


# Exercise 2
@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return (f"<h1>Expense {expense_id}</h1>"
                    f"<p>{escape(expense['category'])}: €{expense['amount']:.2f}</p>")
    abort(404)


# Exercise 3
@app.route("/expenses")
def list_expenses():
    total = sum(e["amount"] for e in EXPENSES)
    return render_template("expenses.html", expenses=EXPENSES, total=total)


# Exercise 4
@app.route("/expenses/new", methods=["GET", "POST"])
def new_expense():
    if request.method == "GET":
        return render_template("new_expense.html")

    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    amount_text = request.form.get("amount", "").strip()

    if not category:
        return "Category is required.", 400
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number.", 400
    if amount <= 0:
        return "Amount must be greater than 0.", 400

    EXPENSES.append({"id": next_id(), "category": category,
                     "amount": amount, "description": description})
    return redirect(url_for("list_expenses"))


# Exercise 5
@app.route("/api/expenses", methods=["GET"])
def api_list():
    return jsonify(EXPENSES)


@app.route("/api/expenses", methods=["POST"])
def api_create():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send the expense as a JSON object"}), 400

    category = str(data.get("category", "")).strip()
    amount = data.get("amount")
    if not category or isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
        return jsonify({"error": "category and a positive numeric amount are required"}), 400

    new_expense = {"id": next_id(), "category": category,
                   "amount": float(amount), "description": str(data.get("description", ""))}
    EXPENSES.append(new_expense)
    return jsonify(new_expense), 201


@app.route("/api/expenses/<int:expense_id>", methods=["GET"])
def api_get(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
