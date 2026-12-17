# Exercise 1: Hello FastAPI
# Run with: uv run fastapi dev app1.py   then open http://127.0.0.1:8000/docs

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello"}


@app.get("/health")
def health():
    return {"status": "ok"}
