import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from pydantic import BaseModel

app = FastAPI(title="SoftHub API", version="8.0.1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:1420", "http://localhost:5173", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_URL = "https://bstores.pythonanywhere.com"

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str

class CheckLicenseRequest(BaseModel):
    license: str
    hwid: str
    version: str

@app.post("/api/login")
async def login(req: LoginRequest):
    try:
        resp = requests.post(f"{API_URL}/login", json=req.dict(), timeout=60)
        return resp.json()
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/register")
async def register(req: RegisterRequest):
    try:
        resp = requests.post(f"{API_URL}/register", json=req.dict(), timeout=15)
        return resp.json()
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/check-license")
async def check_license(req: CheckLicenseRequest):
    try:
        resp = requests.post(f"{API_URL}/check", json=req.dict(), timeout=15)
        return resp.json()
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/api/softs")
async def get_softs():
    import json
    from pathlib import Path
    softs_file = Path(__file__).parent / "softs.json"
    if softs_file.exists():
        with open(softs_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"softs": [], "categories": []}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)