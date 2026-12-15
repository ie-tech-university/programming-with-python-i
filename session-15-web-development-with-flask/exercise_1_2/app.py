# Save as app.py and run with: uv run app.py

from flask import Flask

app = Flask(__name__)

# TODO: @app.route("/") -> return welcome HTML
@app.route("/")
def home():
    return "<h1>Welcome to the expense manager!</h1>"
# TODO: @app.route("/about") -> return about info
@app.route("/about")
def about():
    return "<h1>About</h1><p>A simple Flask expense manager.</p>"



from flask import abort
from markupsafe import escape

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]

# TODO: @app.route("/hello/<name>") -> greeting (escape the name)
@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {escape(name)}!</h1>"
# TODO: @app.route("/expenses/<int:expense_id>") -> the matching expense, or 404
@app.route("/expenses/<int:expense_id>")
def expense_detail(expense_id):
    expense = next((row for row in EXPENSES if row["id"] == expense_id), None)
    if expense is None:
        abort(404)
    return f"<h1>{escape(expense['category'])}</h1><p>Amount: {expense['amount']:.2f}</p>"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
