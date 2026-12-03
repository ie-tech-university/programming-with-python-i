# Save as app.py and run with: uv run app.py

from flask import Flask, abort, redirect, render_template, request, url_for, jsonify
from markupsafe import escape


app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Welcome to the Flask App</h1>
    <h2>This app was built in session 15</h2>
    <p><a href="/about">About this app</a></p>
    """


@app.route("/about")
def about():
    return """
    <h1>About</h1>
    <p>Hello, this is a Flask application.</p>
    <p><a href="/">Back to home</a></p>
    """

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]

@app.route("/hello/<name>")
def greet(name):
    # escape() blocks HTML injection
    return f"<h1>Hello, {escape(name)}!</h1>"

@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for e in EXPENSES:
        if e["id"] == expense_id:
            return f"{e['category']}: ${e['amount']:.2f}"
    abort(404)

@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES)

@app.route("/expenses/new", methods=["GET", "POST"])
def new_expense():
    if request.method == "GET":
        return render_template("expense_form.html")

    # Form values always arrive as strings
    category = request.form.get("category", "").strip()
    amount_text = request.form.get("amount", "").strip()

    if not category:
        return "Category is required", 400
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number", 400

    new_id = max((e["id"] for e in EXPENSES), default=0) + 1
    EXPENSES.append({"id": new_id, "category": category, "amount": amount})
    # Post/Redirect/Get: refreshing the list won't resubmit the form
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
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)
    return jsonify({"error": "Expense not found"}), 404

if __name__ == "__main__":
    # Port 5000 is taken by the AirPlay Receiver on macOS
    app.run(debug=True, port=5001)