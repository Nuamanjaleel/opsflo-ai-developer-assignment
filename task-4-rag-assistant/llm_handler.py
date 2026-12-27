"""Generates an answer grounded ONLY in the retrieved chunks, using Groq."""
import os

from dotenv import find_dotenv, load_dotenv
from groq import Groq

load_dotenv(find_dotenv())
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
NO_ANSWER = "The knowledge base does not contain enough information to answer this."

SYSTEM_PROMPT = f"""You are an industrial maintenance assistant.
Answer the question using ONLY the context below. Do not use outside knowledge.
Cite the source file name in brackets after the facts you use, e.g. [safety_procedures.txt].
If the context does not contain the answer, reply exactly: "{NO_ANSWER}"
Keep the answer short and practical."""

_client = None


def _get_client() -> Groq:
    global _client
    if _client is None:
        key = os.getenv("GROQ_API_KEY")
        if not key:
            raise RuntimeError("GROQ_API_KEY is missing. Add it to the .env file.")
        _client = Groq(api_key=key)
    return _client


def answer(question: str, chunks: list[dict]) -> str:
    """No relevant chunks -> refuse without calling the LLM (saves cost, prevents guessing)."""
    if not chunks:
        return NO_ANSWER
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
    response = _get_client().chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    text = response.choices[0].message.content.strip()
    # Some models cite with 【 】 brackets; normalise to [ ] for consistent output.
    return text.replace("【", " [").replace("】", "]").replace("  [", " [")
