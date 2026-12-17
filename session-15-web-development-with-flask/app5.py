# Exercise 5: JSON API (builds on the Exercise 3 and 4 app)
# Uses templates/expenses.html and templates/new_expense.html
# Run with: uv run app5.py   then open http://127.0.0.1:5000/api/expenses
# Test the API without a server with: uv run test_app5.py

from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)

EXPENSES = [
    {"category": "Food", "amount": 25.50, "description": "Lunch"},
    {"category": "Transport", "amount": 30.00, "description": "Metro"},
    {"category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


# Exercise 3 route
@app.route("/expenses")
def list_expenses():
    return render_template("expenses.html", expenses=EXPENSES)


# Exercise 4 route
@app.route("/expenses/new", methods=["GET", "POST"])
def new_expense():
    if request.method == "GET":
        return render_template("new_expense.html")

    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()
    description = request.form.get("description", "").strip()

    if not category:
        return "Category is required", 400
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number", 400

    EXPENSES.append({"category": category, "amount": amount, "description": description})
    return redirect(url_for("list_expenses"))


# Exercise 5 routes
# EXPENSES from Exercise 3 has no "id" field, so an expense's id is its position in the list (starting at 1)
def with_id(expense_id, expense):
    return {"id": expense_id, **expense}


@app.route("/api/expenses", methods=["GET"])
def api_list_expenses():
    return jsonify([with_id(i, e) for i, e in enumerate(EXPENSES, start=1)])


@app.route("/api/expenses", methods=["POST"])
def api_create_expense():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object"}), 400

    category = str(data.get("category", "")).strip()
    if not category:
        return jsonify({"error": "category is required"}), 400
    try:
        amount = float(data.get("amount"))
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be a number"}), 400

    expense = {"category": category, "amount": amount, "description": data.get("description", "")}
    EXPENSES.append(expense)
    new_expense = with_id(len(EXPENSES), expense)
    return jsonify(new_expense), 201


@app.route("/api/expenses/<int:expense_id>", methods=["GET"])
def api_get_expense(expense_id):
    if 1 <= expense_id <= len(EXPENSES):
        return jsonify(with_id(expense_id, EXPENSES[expense_id - 1]))
    return jsonify({"error": "Expense not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
