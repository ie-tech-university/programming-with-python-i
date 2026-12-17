# Exercise 3: Templates
# Uses templates/expenses.html
# Run with: uv run app3.py   then open http://127.0.0.1:5000/expenses

from flask import Flask, render_template

app = Flask(__name__)

EXPENSES = [
    {"category": "Food", "amount": 25.50, "description": "Lunch"},
    {"category": "Transport", "amount": 30.00, "description": "Metro"},
    {"category": "Entertainment", "amount": 120.00, "description": "Concert"},
]


@app.route("/expenses")
def list_expenses():
    return render_template("expenses.html", expenses=EXPENSES)


if __name__ == "__main__":
    app.run(debug=True)
