"""Embeds chunks and stores them in ChromaDB (persistent, local).

YOUR TASK (Nuaman):
- Embedding model: sentence-transformers "all-MiniLM-L6-v2" (free, runs locally)
  via chromadb.utils.embedding_functions.SentenceTransformerEmbeddingFunction
- client = chromadb.PersistentClient(path="vector_db")
- `build_index(chunks)`: get_or_create_collection("maintenance_docs", embedding_function=...)
   then collection.upsert(ids=..., documents=..., metadatas=[{"source": ...}])
- `get_collection()`: returns the same collection for querying
- Interview question to prepare: why must documents and queries use the SAME embedding model?
"""
