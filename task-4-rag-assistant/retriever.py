"""Finds the chunks most similar in meaning to the user's question."""
from vector_store import get_collection

# Cosine distance above this = not relevant enough to use as context.
# Chosen by testing the sample questions (see README).
MAX_DISTANCE = 0.65


def retrieve(question: str, k: int = 3) -> list[dict]:
    """Return up to k relevant chunks: [{"text", "source", "distance"}], closest first."""
    res = get_collection().query(query_texts=[question], n_results=k)
    chunks = []
    for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        if dist <= MAX_DISTANCE:  # relevance gate: drop off-topic matches
            chunks.append({"text": text, "source": meta["source"], "distance": round(dist, 3)})
    return chunks
