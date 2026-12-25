from mcp.server.fastmcp import FastMCP
from src.rag import answer_question, ingest_document, search_chunks

mcp = FastMCP("agentic-rag-mcp-toolkit")

@mcp.tool()
def add_document(title: str, content: str, source: str = "") -> dict:
    """Chunk, embed, and store a text document in the RAG knowledge base."""
    return ingest_document(title, content, source or None)

@mcp.tool()
def search_knowledge_base(query: str, top_k: int = 5) -> list[dict]:
    """Find relevant document chunks using semantic vector search."""
    return search_chunks(query, top_k)

@mcp.tool()
def ask_knowledge_base(question: str, top_k: int = 5) -> dict:
    """Answer a question using retrieved knowledge-base context."""
    return answer_question(question, top_k)

if __name__ == "__main__":
    mcp.run(transport="stdio")
