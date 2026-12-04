from fastapi import FastAPI

app = FastAPI()

# TODO: @app.get("/") -> {"message": "Hello"}
@app.get("/")
def greeting():
    return {"message": "Hello"}

# TODO: @app.get("/health") -> {"status": "ok"}
@app.get("/health")
def health():
    return {"status": "ok"}