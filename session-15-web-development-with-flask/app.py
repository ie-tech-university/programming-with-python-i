# Save as app.py and run with: uv run app.py
# Then open http://127.0.0.1:5000 in your browser. Stop the server with CTRL+C.

from flask import Flask, abort, render_template
from markupsafe import escape

app = Flask(__name__)

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50, "description": "Lunch"},
    {"id": 2, "category": "Transport", "amount": 30.00, "description": "Metro"},
    {"id": 3, "category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


# ---------- Exercise 1: Hello Flask ----------

@app.route("/")
def home():
    return (
        "<h1>Hello, Welcome to the Website!</h1>"
        '<p><a href="/about">About us</a></p>'
        '<p><a href="/hello/Latiko">Say hello</a></p>'
        '<p><a href="/expenses/1">Expense 1</a> | <a href="/expenses/2">Expense 2</a></p>'
        '<p><a href="/expenses">All expenses (table)</a></p>'
    )


@app.route("/about")
def about():
    return (
        "<h1>About Us</h1>"
        "<p>Welcome to our website! We help you keep track of your expenses.</p>"
        '<p><a href="/">Back home</a></p>'
    )


# ---------- Exercise 2: Dynamic Routes ----------

@app.route("/hello/<name>")
def hello(name):
    # escape() stops someone from injecting HTML/JavaScript through the URL
    return f"<h1>Hello, {escape(name)}!</h1>"


@app.route("/expenses/<int:expense_id>")
def show_expenses(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return (
                f"<h1>Expense {expense['id']}</h1>"
                f"<p>Category: {escape(expense['category'])}</p>"
                f"<p>Amount: ${expense['amount']:.2f}</p>"
            )
    abort(404)  # no expense has that id


# ---------- Exercise 3: Templates ----------

@app.route("/expenses")
def list_expenses():
    # Python prepares the data; templates/expenses.html decides how it looks.
    return render_template("expenses.html", expenses=EXPENSES)


if __name__ == "__main__":
    app.run(debug=True)
