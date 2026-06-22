# main.py — FastAPI entry point
from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db

# Runs init_db once on startup, cleans up on shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title="RAG Pipeline — pgvector demo",
    lifespan=lifespan
)

@app.get("/health")
async def health():
    return {"status": "running"}