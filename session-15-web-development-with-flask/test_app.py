from app import app


# Exercise Notebook, Exercise 5: JSON API
if __name__ == "__main__":
    client = app.test_client()

    # 1. List all expenses (200)
    response = client.get("/api/expenses")
    print(response.status_code, response.get_json())

    # 2. Create an expense (201)
    response = client.post(
        "/api/expenses",
        json={"category": "Food", "amount": 25.50}
    )
    print(response.status_code, response.get_json())

    # 3. Retrieve the expense created above (200)
    new_id = response.get_json()["id"]
    response = client.get(f"/api/expenses/{new_id}")
    print(response.status_code, response.get_json())

    # 4. Submit an expense without a category (400)
    response = client.post("/api/expenses", json={"amount": 25.50})
    print(response.status_code, response.get_json())

    # 5. Look up an unknown ID (404)
    response = client.get("/api/expenses/999")
    print(response.status_code, response.get_json())
