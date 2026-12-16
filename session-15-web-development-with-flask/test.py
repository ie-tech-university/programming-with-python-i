from app import app

response = app.test_client().post("/api/expenses", json={"category": "Books", "amount": 15})
print(response.status_code, response.get_json())