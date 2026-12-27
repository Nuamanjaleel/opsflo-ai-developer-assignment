"""Creates embeddings and stores them in a persistent local ChromaDB collection.

Embedding model: sentence-transformers all-MiniLM-L6-v2 (free, runs locally, 384-dim vectors).
The SAME model embeds documents and questions, otherwise their vectors would not be comparable.
"""
from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

DB_DIR = Path(__file__).parent / "vector_db"
COLLECTION = "maintenance_docs"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

_embedder = None


def _embedding_function():
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformerEmbeddingFunction(model_name=EMBEDDING_MODEL)
    return _embedder


def get_collection():
    client = chromadb.PersistentClient(path=str(DB_DIR))
    return client.get_or_create_collection(
        name=COLLECTION,
        embedding_function=_embedding_function(),
        metadata={"hnsw:space": "cosine"},  # cosine distance: 0 = identical meaning
    )


def build_index(chunks: list[dict]) -> int:
    """Embed and store all chunks. upsert() means re-running does not create duplicates."""
    collection = get_collection()
    collection.upsert(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"]} for c in chunks],
    )
    return collection.count()
