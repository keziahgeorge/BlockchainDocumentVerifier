from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Document
from hash_utils import generate_hash
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/upload")
def upload(file: UploadFile = File(...), owner: str = "user", db: Session = Depends(get_db)):
    
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    file.file.seek(0)
    file_hash = generate_hash(file.file)

    new_doc = Document(
        filename=file.filename,
        owner=owner,
        hash=file_hash
    )

    db.add(new_doc)
    db.commit()

    return {
        "filename": file.filename,
        "hash": file_hash,
        "message": "Uploaded successfully"
    }