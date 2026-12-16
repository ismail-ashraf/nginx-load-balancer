
import os
from fastapi import FastAPI

app = FastAPI()

SERVER_NAME = os.getenv("SERVER_NAME", "unknown")


@app.get("/")
def get_server():
    return {
        "server": SERVER_NAME,
        "message": f"Hello from {SERVER_NAME}"
    }
