"""Finds the top-k most relevant chunks for a question.

YOUR TASK (Nuaman):
- `retrieve(question, k=3) -> list[dict]`
  results = collection.query(query_texts=[question], n_results=k)
  return [{"text":..., "source":..., "distance":...}, ...]
- Optional: drop chunks whose distance is above a threshold, so off-topic
  questions get no context (you did this "relevance gate" in FinAI Ops).
"""
