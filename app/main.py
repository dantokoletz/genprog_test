from fastapi import FastAPI

app = FastAPI()

@app.get("/status")
def status():
    return {"name": "Software Name", "version": "1.0.0"}
