# Save as app.py and run with: uv run app.py

from flask import Flask, abort, render_template
from markupsafe import escape

EXPENSES = [
    {"id": 1, "category": "Food", "amount": 25.50},
    {"id": 2, "category": "Transport", "amount": 30.00},
]

app = Flask(__name__)

# TODO: @app.route("/") -> return welcome HTML

@app.route("/")
def home():
    return "<h1>Welcome</h1>"

# TODO: @app.route("/about") -> return about info

@app.route("/about")
def about():
    return "<h1>about information</h1>"


# TODO: @app.route("/hello/<name>") -> greeting (escape the name)
@app.route("/hello/<name>")
def greeting(name):
    return f"<h1>Hello {escape(name)}</h1>"
    
# TODO: @app.route("/expenses/<int:expense_id>") -> the matching expense, or 404

@app.route("/expenses/<int:expense_id>")
def show_expense(expense_id):
    for e in EXPENSES:
        if e["id"] == expense_id:
            return f"{e['id']}: {e['category']}: {e['amount']}"
        
    abort(404)
    
    
EXPENSES2 = [
    {"category": "Food", "amount": 25.50, "description": "Lunch"},
    {"category": "Transport", "amount": 30.00, "description": "Metro"},
    {"category": "Entertainment", "amount": 120.00, "description": "Concert"},
]

# TODO: Route that renders template with expenses
@app.route("/expenses")
def expenses():
    return render_template("expenses.html", expenses=EXPENSES2)
# TODO: Create templates/expenses.html with a for loop table


if __name__ == "__main__":
    app.run(debug=True, port=5001)