"""Generates an answer grounded ONLY in the retrieved chunks (Groq).

YOUR TASK (Nuaman):
- Prompt: answer using only the context; if the answer is not in the context,
  reply exactly "The knowledge base does not contain enough information to answer this."
- Put each chunk in the context with its source name so the answer can cite it.
- `answer(question, chunks) -> str`
- If chunks is empty, return the "not enough information" message WITHOUT calling the LLM.
"""
