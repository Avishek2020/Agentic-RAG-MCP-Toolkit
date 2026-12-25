from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.config import settings
from src.database import initialize_database
from src.rag import answer_question, ingest_document, search_chunks

app = FastAPI(title=settings.app_name, version="0.1.0")

class IngestRequest(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    content: str = Field(min_length=1)
    source: str | None = None

class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)

class AskRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)

@app.on_event("startup")
def startup():
    initialize_database()

@app.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}

@app.post("/documents")
def add_document(request: IngestRequest):
    try:
        return ingest_document(request.title, request.content, request.source)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.post("/search")
def search(request: SearchRequest):
    try:
        return {"results": search_chunks(request.query, request.top_k)}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.post("/ask")
def ask(request: AskRequest):
    try:
        return answer_question(request.question, request.top_k)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
