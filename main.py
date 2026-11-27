import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
ALERTS = []  # in-memory; fine for a prototype

@app.get("/")
def elder():
    return FileResponse("static/elder.html")

@app.get("/family")
def family():
    return FileResponse("static/family.html")

@app.get("/api/health")
def health():
    return {"ok": True, "ai_key_set": bool(os.getenv("LLM_API_KEY"))}

app.mount("/static", StaticFiles(directory="static"), name="static")