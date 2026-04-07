from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Document
from hash_utils import generate_hash

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/verify")
def verify(file: UploadFile = File(...), db: Session = Depends(get_db)):
    
    file_hash = generate_hash(file.file)

    doc = db.query(Document).filter_by(hash=file_hash).first()

    if doc:
        return {
            "result": "Valid Document",
            "filename": doc.filename,
            "owner": doc.owner
        }
    else:
        return {
            "result": "Tampered or Unknown Document"
        }