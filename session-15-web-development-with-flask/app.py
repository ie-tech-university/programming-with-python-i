from math import isfinite

from flask import Flask, jsonify, redirect, render_template, request, url_for
from markupsafe import escape


# exercise 1
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello World!<h1><a href=http://127.0.0.1:5000/IE>IE</a>"

@app.route("/IE/<student>")
def iepage(student):
    return f"<h1>Hello, {escape(student)}, come to the IE!<h1>"


# exercise 2

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]

# TODO: @app.route("/hello/<name>") -> greeting (escape the name)
# TODO: @app.route("/expenses/<int:expense_id>") -> the matching expense, or 404

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {escape(name)}!<h1>"

@app.route("/expenses/<int:expense_id>")
def show_expenses(expense_id):
    for expense in EXPENSES:
        if expense_id == expense["id"]:
            return f"{expense['category']}: {expense['amount']:.2f}"
        
    return "Expense not found", 404


# exercise 3


EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]

# TODO: Route that renders template with expenses
# TODO: Create templates/expenses.html with a for loop table

@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES)


# exercise 4

@app.route("/expenses/new", methods=["GET", "POST"])
def add_expense():
    if request.method == "GET":
        return render_template("add.html")

    category = request.form.get("category", "").strip()
    if not category:
        return "Category is required.", 400

    try:
        amount = float(request.form.get("amount", ""))
    except ValueError:
        return "Amount must be a number.", 400
    if not isfinite(amount):
        return "Amount must be a finite number.", 400

    EXPENSES.append({"id": len(EXPENSES) + 1, "category": category, "amount": amount})
    return redirect(url_for("expenses"))

# exercise 5

@app.route("/api/expenses")
def api_expenses():
    return jsonify(EXPENSES)

@app.route("/api/expenses/<int:expense_id>")
def api_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)
    return jsonify({"error": "Expense not found"}), 404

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


client = app.test_client()

response = client.get("/api/expenses")

print(response.status_code)
print(response.get_json())


response = client.post(
    "/api/expenses",
    json={"category": "Food", "amount": 25.50}
)

print(response.status_code)
print(response.get_json())


response = client.get("/api/expenses/4")

print(response.status_code)
print(response.get_json())


response = client.post(
    "/api/expenses",
    json={"amount": 25.50}
)

print(response.status_code)
print(response.get_json())

if __name__ == "__main__":
    app.run(debug=True)