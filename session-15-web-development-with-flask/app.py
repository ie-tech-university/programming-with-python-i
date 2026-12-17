# Save as app.py and run with: uv run app.py

from flask import Flask, abort, jsonify, redirect, render_template, render_template_string, request, url_for
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]

FORM = """
<form method="post">
  <input name="name">
  <input name="email">
  <button type="submit">Send</button>
</form>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        if not name or not email:
            return "Name and email are required."
        return redirect(url_for("success"))
    return "<h1>Welcome</h1>" + FORM


@app.route("/about")
def about():
    return "<p>About this app</p>"


@app.route("/hello/<name>")
def greet(name):
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return f"{expense['category']}: ${expense['amount']:.2f}"
    abort(404)


@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES)


@app.route("/expenses/new", methods=["GET", "POST"])
def add_expense():
    if request.method == "GET":
        return render_template("add.html")
    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()
    if not category:
        return "Category is required.", 400
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number.", 400
    EXPENSES.append({"id": len(EXPENSES) + 1, "category": category, "amount": amount})
    return redirect(url_for("expenses"))


@app.route("/api/expenses", methods=["GET"])
def api_expenses():
    return jsonify(EXPENSES)


@app.route("/api/expenses", methods=["POST"])
def api_create_expense():
    data = request.get_json(silent=True) or {}
    category = data.get("category")
    amount = data.get("amount")
    if not category or not isinstance(amount, (int, float)):
        return jsonify({"error": "category and a numeric amount are required"}), 400
    new_expense = {"id": len(EXPENSES) + 1, "category": category, "amount": amount}
    EXPENSES.append(new_expense)
    return jsonify(new_expense), 201


@app.route("/api/expenses/<int:expense_id>")
def api_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)
    return jsonify({"error": "Expense not found"}), 404


@app.route("/success")
def success():
    return "Success!"


if __name__ == "__main__":
    app.run(debug=True)
