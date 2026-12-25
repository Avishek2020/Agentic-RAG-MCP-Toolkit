from openai import OpenAI
from src.config import settings

def client():
    if not settings.openai_api_key or settings.openai_api_key == "replace-me":
        raise RuntimeError("Set OPENAI_API_KEY in .env")
    return OpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)

def embed_texts(texts: list[str]) -> list[list[float]]:
    if not texts:
        return []
    response = client().embeddings.create(
        model=settings.embedding_model,
        input=texts,
        dimensions=settings.embedding_dimensions,
    )
    vectors = [item.embedding for item in response.data]
    if any(len(v) != settings.embedding_dimensions for v in vectors):
        raise ValueError("Embedding dimension mismatch. Match EMBEDDING_DIMENSIONS to your model.")
    return vectors

def embed_query(text: str) -> list[float]:
    return embed_texts([text])[0]
