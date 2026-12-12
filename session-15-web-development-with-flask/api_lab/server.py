
import json
import time
import hashlib
from pathlib import Path
from flask import Flask, jsonify, request, redirect

app = Flask(__name__)

DATA_FILE = Path(__file__).with_name("expenses.json")

TOKENS = {
    "student-token": "student",
    "admin-token": "admin",
}

REQUEST_HISTORY = []
RATE_LIMIT = 10
RATE_WINDOW = 10


# PERSISTENT STORAGE

def load_expenses():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())

    return [
        {"id": 1, "category": "Food", "amount": 25.50},
        {"id": 2, "category": "Transport", "amount": 30.00},
        {"id": 3, "category": "Entertainment", "amount": 120.00},
    ]


def save_expenses():
    DATA_FILE.write_text(
        json.dumps(EXPENSES, indent=4)
    )


EXPENSES = load_expenses()


# ERROR RESPONSES

def error(message, status):
    return jsonify({
        "error": message,
        "status": status
    }), status


# AUTHENTICATION

def get_role():
    token = request.headers.get("Authorization", "")
    token = token.removeprefix("Bearer ")
    return TOKENS.get(token)


# VALIDATION

def validate_expense(data):
    if not isinstance(data, dict):
        return "Invalid JSON"

    category = data.get("category")
    amount = data.get("amount")

    if not isinstance(category, str) or not category.strip():
        return "Category is required"

    if type(amount) not in (int, float):
        return "Amount must be numeric"

    if amount <= 0 or not float("-inf") < amount < float("inf"):
        return "Amount must be positive and finite"

    return None


# HOME PAGE

@app.route("/")
def home():
    return """
    <h1>Local Expense API</h1>
    <p>Your Flask server is running.</p>
    <ul>
        <li><a href="/api/expenses">All expenses</a></li>
        <li><a href="/api/expenses/1">Expense 1</a></li>
        <li><a href="/api/expenses/999">Unknown expense</a></li>
        <li><a href="/api/health">Server health</a></li>
        <li><a href="/api/slow">Slow response</a></li>
    </ul>
    """


# HEALTH CHECK

@app.route("/api/health")
def health():
    return jsonify({
        "status": "online",
        "expenses": len(EXPENSES)
    })


# GET: FILTERING, PAGINATION AND CACHING

@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    category = request.args.get("category")
    limit = request.args.get("limit", 20, type=int)
    offset = request.args.get("offset", 0, type=int)

    if limit <= 0 or offset < 0:
        return error("Invalid pagination", 400)

    results = EXPENSES.copy()

    if category:
        results = [
            e for e in results
            if e["category"].lower() == category.lower()
        ]

    data = {
        "total": len(results),
        "limit": limit,
        "offset": offset,
        "expenses": results[offset:offset + limit]
    }

    etag = hashlib.sha256(
        json.dumps(data, sort_keys=True).encode()
    ).hexdigest()

    if request.if_none_match.contains(etag):
        response = app.response_class(status=304)
        response.set_etag(etag)
        return response

    response = jsonify(data)
    response.set_etag(etag)
    response.headers["Cache-Control"] = "no-cache"

    return response


# GET: INDIVIDUAL EXPENSE

@app.route("/api/expenses/<int:expense_id>")
def get_expense(expense_id):
    for expense in EXPENSES:
        if expense["id"] == expense_id:
            return jsonify(expense)

    return error("Expense not found", 404)


# POST: CREATE EXPENSE

@app.route("/api/expenses", methods=["POST"])
def create_expense():
    if not get_role():
        return error("Authentication required", 401)

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error("Invalid JSON", 400)

    message = validate_expense(data)

    if message:
        return error(message, 422)

    expense = {
        "id": max(
            (e["id"] for e in EXPENSES),
            default=0
        ) + 1,
        "category": data["category"].strip(),
        "amount": data["amount"]
    }

    EXPENSES.append(expense)
    save_expenses()

    response = jsonify(expense)
    response.status_code = 201
    response.headers["Location"] = (
        f"/api/expenses/{expense['id']}"
    )

    return response


# PUT AND PATCH: UPDATE EXPENSE

@app.route(
    "/api/expenses/<int:expense_id>",
    methods=["PUT", "PATCH"]
)
def update_expense(expense_id):
    if not get_role():
        return error("Authentication required", 401)

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error("Invalid JSON", 400)

    for expense in EXPENSES:
        if expense["id"] == expense_id:

            if request.method == "PATCH":
                updated = {**expense, **data}
            else:
                updated = data

            message = validate_expense(updated)

            if message:
                return error(message, 422)

            expense["category"] = updated["category"].strip()
            expense["amount"] = updated["amount"]

            save_expenses()
            return jsonify(expense)

    return error("Expense not found", 404)


# DELETE: ADMIN ONLY

@app.route(
    "/api/expenses/<int:expense_id>",
    methods=["DELETE"]
)
def delete_expense(expense_id):
    role = get_role()

    if not role:
        return error("Authentication required", 401)

    if role != "admin":
        return error("Admin permission required", 403)

    for expense in EXPENSES:
        if expense["id"] == expense_id:
            EXPENSES.remove(expense)
            save_expenses()
            return "", 204

    return error("Expense not found", 404)


# RATE LIMITING

@app.route("/api/limited")
def limited():
    now = time.monotonic()

    REQUEST_HISTORY[:] = [
        t for t in REQUEST_HISTORY
        if now - t < RATE_WINDOW
    ]

    if len(REQUEST_HISTORY) >= RATE_LIMIT:
        response = jsonify({
            "error": "Too many requests"
        })

        response.status_code = 429
        response.headers["Retry-After"] = str(RATE_WINDOW)

        return response

    REQUEST_HISTORY.append(now)

    return jsonify({
        "status": "accepted",
        "remaining": RATE_LIMIT - len(REQUEST_HISTORY)
    })


# REDIRECTION

@app.route("/api/old-expenses")
def old_expenses():
    return redirect("/api/expenses", code=302)


# SLOW RESPONSE

@app.route("/api/slow")
def slow():
    time.sleep(5)
    return jsonify({"message": "Finished processing"})


# SIMULATED HTTP ERRORS

@app.route("/api/simulate/<int:status>")
def simulate(status):
    messages = {
        400: "Bad request",
        401: "Authentication required",
        403: "Access forbidden",
        404: "Resource not found",
        409: "Duplicate resource conflict",
        422: "Validation failed",
        429: "Rate limit exceeded",
        500: "Internal server error",
        502: "Bad gateway",
        503: "Service temporarily unavailable",
        504: "Gateway timeout",
    }

    if status not in messages:
        return error("Unsupported simulation", 400)

    response = jsonify({
        "error": messages[status],
        "status": status
    })

    response.status_code = status

    if status in (429, 503):
        response.headers["Retry-After"] = "2"

    return response


# TEMPORARY FAILURE THAT RECOVERS

FAILURE_COUNT = 0


@app.route("/api/unstable")
def unstable():
    global FAILURE_COUNT

    FAILURE_COUNT += 1

    if FAILURE_COUNT % 3 != 0:
        return error("Temporary service failure", 503)

    return jsonify({
        "message": "Service recovered",
        "attempt": FAILURE_COUNT
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )
