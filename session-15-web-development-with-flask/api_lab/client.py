
import requests
import json
import time
import random
from pathlib import Path

BASE_URL = "http://127.0.0.1:5001"

CACHE_FILE = Path(__file__).with_name("cache.json")

STUDENT_HEADERS = {
    "Authorization": "Bearer student-token"
}

ADMIN_HEADERS = {
    "Authorization": "Bearer admin-token"
}

RETRYABLE_CODES = {429, 500, 502, 503, 504}


# REUSABLE HTTP CLIENT

def fetch(
    endpoint,
    method="GET",
    params=None,
    data=None,
    headers=None,
    timeout=3,
    max_attempts=3
):
    url = BASE_URL + endpoint

    method = method.upper()

    # Avoid automatically repeating write operations
    attempts = max_attempts if method == "GET" else 1

    for attempt in range(attempts):

        print(f"\n{method} {url}")
        print(f"Attempt {attempt + 1}/{attempts}")

        try:
            response = requests.request(
                method=method,
                url=url,
                params=params,
                json=data,
                headers=headers,
                timeout=timeout
            )

            status = response.status_code

            print(f"HTTP {status} {response.reason}")

            if status == 204:
                print("Success: no response body")
                return response

            if status == 304:
                print("Cached data is still valid")
                return response

            if status == 401:
                print("Missing or invalid credentials")

            elif status == 403:
                print("Insufficient permissions")

            elif status == 404:
                print("Resource not found")

            elif status == 405:
                print("HTTP method not supported")

            elif status == 409:
                print("Resource conflict")

            elif status == 422:
                print("Validation failed")

            elif status == 429:
                print("Rate limit exceeded")

            if status in RETRYABLE_CODES:
                if attempt < attempts - 1:

                    retry_after = response.headers.get(
                        "Retry-After"
                    )

                    if retry_after and retry_after.isdigit():
                        delay = int(retry_after)
                    else:
                        delay = 2 ** attempt + random.uniform(0, 1)

                    print(f"Retrying in {delay:.2f}s")
                    time.sleep(delay)
                    continue

            response.raise_for_status()

            print(json.dumps(response.json(), indent=2))

            return response

        except requests.exceptions.Timeout:
            print("Request timed out")

        except requests.exceptions.ConnectionError:
            print("Cannot connect to server")

        except requests.exceptions.HTTPError as exc:
            print(f"HTTP error: {exc}")

            if exc.response is not None:
                print(exc.response.text)

            return None

        except requests.exceptions.RequestException as exc:
            print(f"Request failed: {exc}")
            return None

        if attempt < attempts - 1:
            delay = 2 ** attempt + random.uniform(0, 1)
            print(f"Retrying in {delay:.2f}s")
            time.sleep(delay)

    print("Maximum attempts reached")
    return None


# CONDITIONAL HTTP CACHING

def cached_fetch():
    cached = {}

    if CACHE_FILE.exists():
        try:
            cached = json.loads(CACHE_FILE.read_text())
        except (ValueError, OSError):
            cached = {}

    headers = {}

    if cached.get("etag"):
        headers["If-None-Match"] = cached["etag"]

    response = fetch(
        "/api/expenses",
        headers=headers
    )

    if response is None:
        print("Unable to retrieve expenses")
        return None

    if response.status_code == 304:
        print("Reading data from local cache")
        print(json.dumps(cached["data"], indent=2))
        return cached["data"]

    data = response.json()

    CACHE_FILE.write_text(json.dumps({
        "etag": response.headers.get("ETag"),
        "data": data
    }, indent=2))

    print("Cache updated")

    return data


# COMPLETE CRUD DEMONSTRATION

def crud_demo():
    response = fetch(
        "/api/expenses",
        method="POST",
        data={
            "category": "Gym",
            "amount": 45
        },
        headers=STUDENT_HEADERS
    )

    if response is None:
        return

    expense_id = response.json()["id"]
    endpoint = f"/api/expenses/{expense_id}"

    # READ
    fetch(endpoint)

    # REPLACE
    fetch(
        endpoint,
        method="PUT",
        data={
            "category": "Fitness",
            "amount": 50
        },
        headers=STUDENT_HEADERS
    )

    # PARTIAL UPDATE
    fetch(
        endpoint,
        method="PATCH",
        data={"amount": 55},
        headers=STUDENT_HEADERS
    )

    # FORBIDDEN DELETE
    fetch(
        endpoint,
        method="DELETE",
        headers=STUDENT_HEADERS
    )

    # SUCCESSFUL DELETE
    fetch(
        endpoint,
        method="DELETE",
        headers=ADMIN_HEADERS
    )

    # CONFIRM DELETION
    fetch(endpoint)


# ERROR HANDLING DEMONSTRATION

def error_demo():
    for status in [
        400, 401, 403, 404, 409, 422,
        429, 500, 502, 503, 504
    ]:
        fetch(
            f"/api/simulate/{status}",
            max_attempts=1
        )

    # Actual unsupported HTTP method
    fetch(
        "/api/health",
        method="POST"
    )

    # Actual missing authentication
    fetch(
        "/api/expenses",
        method="POST",
        data={"category": "Food", "amount": 25}
    )

    # Actual invalid input
    fetch(
        "/api/expenses",
        method="POST",
        data={"category": "", "amount": "banana"},
        headers=STUDENT_HEADERS
    )


# RATE LIMITING DEMONSTRATION

def rate_limit_demo():
    for i in range(12):
        print(f"\nRequest {i + 1}")
        fetch(
            "/api/limited",
            max_attempts=1
        )


# INTERACTIVE MENU

def main():
    while True:
        print("""
LOCAL API LAB

1. Check server health
2. Fetch all expenses
3. Filter expenses
4. Test pagination
5. Fetch expense by ID
6. Run complete CRUD workflow
7. Test HTTP errors
8. Test timeout
9. Test automatic retries
10. Test rate limiting
11. Test HTTP caching
12. Test redirection
0. Exit
""")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            fetch("/api/health")

        elif choice == "2":
            fetch("/api/expenses")

        elif choice == "3":
            category = input("Category: ")
            fetch(
                "/api/expenses",
                params={"category": category}
            )

        elif choice == "4":
            fetch(
                "/api/expenses",
                params={"limit": 2, "offset": 1}
            )

        elif choice == "5":
            expense_id = input("Expense ID: ")
            fetch(f"/api/expenses/{expense_id}")

        elif choice == "6":
            crud_demo()

        elif choice == "7":
            error_demo()

        elif choice == "8":
            fetch(
                "/api/slow",
                timeout=1,
                max_attempts=2
            )

        elif choice == "9":
            fetch("/api/unstable")

        elif choice == "10":
            rate_limit_demo()

        elif choice == "11":
            cached_fetch()

        elif choice == "12":
            response = fetch("/api/old-expenses")

            if response is not None:
                print("Redirect history:")

                for previous in response.history:
                    print(
                        previous.status_code,
                        previous.headers.get("Location")
                    )

                print("Final URL:", response.url)

        elif choice == "0":
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
