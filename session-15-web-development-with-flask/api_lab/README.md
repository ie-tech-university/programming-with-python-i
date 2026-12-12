# Local HTTP API Lab

Bonus exercise for Session 15: Web Development with Flask.

An integrated Python client and Flask REST API demonstrating
concepts from Sessions 10–15.

## Features

- CRUD operations: GET, POST, PUT, PATCH and DELETE
- JSON serialization and file persistence
- Authentication and role-based authorization
- Filtering and pagination
- HTTP status codes and error handling
- Timeouts and connection failures
- Automatic retries, exponential backoff and jitter
- Rate limiting
- ETag-based conditional caching
- HTTP redirection

## Requirements

Python, Flask and requests.

Install dependencies:

    python -m pip install flask requests

## Running the application

Terminal 1:

    python server.py

Terminal 2:

    python client.py

Browser:

    http://127.0.0.1:5001

## Verification

All 13 client-server experiments passed.
Browser navigation, JavaScript fetch requests and
conditional HTTP caching were also successfully tested.

## Limitations

This is an educational local application.
Authentication uses demonstration tokens, storage uses
JSON files and selected HTTP errors are deliberately simulated.
Not intended for production deployment.
