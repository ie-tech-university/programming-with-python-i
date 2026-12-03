# Save as app.py and run with: uv run app.py

from flask import Flask, abort, render_template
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

if __name__ == "__main__":
    # Port 5000 is taken by the AirPlay Receiver on macOS
    app.run(debug=True, port=5001)