# Exercise 4: Forms (builds on the Exercise 3 app)
# Uses templates/expenses.html and templates/new_expense.html
# Run with: uv run app4.py   then open http://127.0.0.1:5000/expenses/new

from flask import Flask, redirect, render_template, request, url_for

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


if __name__ == "__main__":
    app.run(debug=True)
