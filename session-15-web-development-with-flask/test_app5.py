# Exercise 5: test the JSON API with Flask's test client (no server needed)
# Run with: uv run test_app5.py

from app5 import app

client = app.test_client()

response = client.post("/api/expenses", json={"category": "Food", "amount": 12.5, "description": "Coffee"})
print("POST /api/expenses ->", response.status_code, response.get_json())

response = client.post("/api/expenses", json={"category": "Food", "amount": "abc"})
print("POST with a bad amount ->", response.status_code, response.get_json())

response = client.get("/api/expenses")
print("GET /api/expenses ->", response.status_code, response.get_json())

response = client.get("/api/expenses/1")
print("GET /api/expenses/1 ->", response.status_code, response.get_json())

response = client.get("/api/expenses/999")
print("GET /api/expenses/999 ->", response.status_code, response.get_json())
