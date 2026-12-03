from fastapi import FastAPI

app = FastAPI()

# TODO: @app.get("/") -> {"message": "Hello"}
@app.get("/")
def root():
    return {"message": "Hello!"}

# TODO: @app.get("/health") -> {"status": "ok"}
@app.get("/health")
def root():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)