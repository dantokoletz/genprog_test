import os

from fastapi import FastAPI

app = FastAPI()

@app.get("/status")
async def read_root():
    return {
        "name": "My FastAPI",
        "version": "0.1.0"
    }