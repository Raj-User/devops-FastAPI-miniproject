from fastapi import FastAPI
import os

app = FastAPI(title="DevOps Starter App")

@app.get("/")
def read_root():
    return {
        "message": "Hello from DevOps starter app",
        "environment": os.getenv("APP_ENV", "dev")
    }

@app.get("/health")
def health():
    return {"status": "ok"}
