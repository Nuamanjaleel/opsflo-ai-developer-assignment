"""Splits documents into overlapping chunks.

Why chunk: a whole manual is too long and mixes topics, so retrieval would return
noisy context. Small chunks let us retrieve only the relevant part.
Why overlap: a sentence cut at a chunk boundary still appears whole in one chunk.
"""


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Pack paragraphs into chunks of up to chunk_size characters.
    Each new chunk starts with the last `overlap` characters of the previous one."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks, current = [], ""
    for para in paragraphs:
        if current and len(current) + len(para) + 2 > chunk_size:
            chunks.append(current)
            current = current[-overlap:] + "\n\n" + para  # carry overlap forward
        else:
            current = f"{current}\n\n{para}" if current else para
        # a single very long paragraph is split by characters
        while len(current) > chunk_size:
            chunks.append(current[:chunk_size])
            current = current[chunk_size - overlap:]
    if current:
        chunks.append(current)
    return chunks


def chunk_documents(docs: list[dict], chunk_size: int = 500, overlap: int = 50) -> list[dict]:
    """Return [{"id": "file.txt-0", "text": ..., "source": "file.txt"}, ...]."""
    out = []
    for doc in docs:
        for i, chunk in enumerate(chunk_text(doc["text"], chunk_size, overlap)):
            out.append({"id": f"{doc['source']}-{i}", "text": chunk, "source": doc["source"]})
    return out
