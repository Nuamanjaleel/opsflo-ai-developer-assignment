"""Splits documents into overlapping chunks.

YOUR TASK (Nuaman):
- `chunk_documents(docs, chunk_size=500, overlap=50) -> list[dict]`
  each chunk: {"id": f"{source}-{i}", "text": ..., "source": ...}
- Simple approach: split by paragraphs ("\n\n"), then join paragraphs until
  chunk_size characters; start the next chunk with the last `overlap` characters.
- Be ready to explain in the interview: why chunk at all, and why overlap.
"""
