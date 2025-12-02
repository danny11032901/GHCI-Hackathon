from fastapi import APIRouter, UploadFile, File
import pandas as pd
import os

router = APIRouter()

KB_PATH = "data/kb.csv"

@router.get("/kb")
async def get_kb():
    """Return the knowledge base."""
    if not os.path.exists(KB_PATH):
        return {"rows": []}
    df = pd.read_csv(KB_PATH)
    return df.to_dict(orient="records")

@router.post("/kb")
async def upload_kb(file: UploadFile = File(...)):
    """Upload a new KB CSV."""
    with open(KB_PATH, "wb") as f:
        f.write(await file.read())
    return {"message": "Knowledge base updated"}

@router.get("/ping")
async def ping():
    return {"status": "admin ok"}
