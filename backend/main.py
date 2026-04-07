from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # Add this
from database import Base, engine
from routes import auth, document, verify

app = FastAPI()

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(document.router, prefix="/document", tags=["document"])
app.include_router(verify.router, prefix="/verify", tags=["verify"])

@app.get("/")
def root():
    return {"message": "Document Verification API Running"}