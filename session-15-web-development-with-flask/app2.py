# Exercise 2: Dynamic Routes (builds on the Exercise 1 app)
# Run with: uv run app2.py   then try:
#   http://127.0.0.1:5000/hello/Ana
#   http://127.0.0.1:5000/expenses/1
#   http://127.0.0.1:5000/expenses/99   (404)

from flask import Flask, abort
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]


# Exercise 1 routes
@app.route("/")
def home():
    return "<h1>Welcome to the Expense Tracker!</h1><p>Go to <a href='/about'>About</a>.</p>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>A small Flask app built for Session XV of Programming with Python I.</p>"


# Exercise 2 routes
@app.route("/hello/<name>")
def hello(name):
    # escape() stops a name like <script> from being run as HTML
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    expense = next((e for e in EXPENSES if e["id"] == expense_id), None)
    if expense is None:
        abort(404)
    return f"<h1>Expense {expense['id']}</h1><p>{expense['category']}: {expense['amount']:.2f} EUR</p>"


if __name__ == "__main__":
    app.run(debug=True)
