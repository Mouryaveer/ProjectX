from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models.db import Base, engine
from routers import auth, documents

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Legal Document Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(documents.router)


@app.get("/")
def health():
    return {"status": "ok", "app": "Smart Legal Document Analyzer"}
