import json
from fastapi import FastAPI

app = FastAPI()

@app.get("/status")
async def read_root() -> dict:
    return {"name": "FastAPI", "version": "0.6.2"}