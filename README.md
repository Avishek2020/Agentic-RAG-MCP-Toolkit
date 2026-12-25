# Agentic RAG MCP Toolkit

A starter implementation of retrieval-augmented generation (RAG) using PostgreSQL + pgvector, an OpenAI-compatible API, FastAPI, and MCP.

## Features
- Chunk and ingest text documents.
- Generate embeddings using an OpenAI-compatible embedding endpoint.
- Store vectors in PostgreSQL with pgvector.
- Semantic similarity search.
- RAG question answering with source references.
- FastAPI endpoints and MCP tools.
- Docker Compose setup.

## Requirements
- Python 3.11+
- Docker Desktop, or PostgreSQL 15+ with pgvector
- API key for an OpenAI-compatible embeddings/chat provider

## Quick start on Windows

1. Copy `.env.example` to `.env`.
2. Edit `.env` and set `OPENAI_API_KEY`.
3. Start services:

   ```powershell
   docker compose up --build
   ```

4. Open http://localhost:8000/docs.

5. Ingest a document:

   ```powershell
   Invoke-RestMethod -Method Post -Uri http://localhost:8000/documents `
     -ContentType "application/json" `
     -Body (@{title="Example"; content="pgvector stores embeddings in PostgreSQL."; source="manual"} | ConvertTo-Json)
   ```

6. Ask a question:

   ```powershell
   Invoke-RestMethod -Method Post -Uri http://localhost:8000/ask `
     -ContentType "application/json" `
     -Body (@{question="What does pgvector do?"} | ConvertTo-Json)
   ```

## Run locally

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
# Edit DATABASE_URL and OPENAI_API_KEY
python -m src.init_db
uvicorn src.api:app --host 127.0.0.1 --port 8000 --reload
```

## MCP configuration

Example for an MCP client (replace paths and secrets):

```json
{
  "mcpServers": {
    "agentic-rag-toolkit": {
      "command": "D:\\2026-LEARN\\Agentic-RAG-MCP-Toolkit\\.venv\\Scripts\\python.exe",
      "args": ["-m", "src.mcp_server"],
      "cwd": "D:\\2026-LEARN\\Agentic-RAG-MCP-Toolkit",
      "env": {
        "DATABASE_URL": "postgresql://rag:ragpassword@localhost:5432/ragdb",
        "OPENAI_API_KEY": "YOUR_API_KEY",
        "OPENAI_BASE_URL": "https://api.openai.com/v1",
        "EMBEDDING_MODEL": "text-embedding-3-small",
        "CHAT_MODEL": "gpt-4o-mini"
      }
    }
  }
}
```

## API
- `GET /health`
- `POST /documents` — ingest a document
- `POST /search` — semantic search
- `POST /ask` — answer using retrieved context

## Security
This starter API has no authentication. Keep it local or put it behind an authenticated gateway. Do not commit `.env` or secrets. Treat retrieved documents as untrusted reference data. Add tenant isolation, rate limits, TLS, backups, and monitoring before production use.

## Licence
MIT. See `LICENSE`.
