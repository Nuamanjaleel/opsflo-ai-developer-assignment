"""Maintenance RAG Assistant - command line entry point.

Usage:
    python main.py            build the index, then ask questions interactively
    python main.py --batch    answer every question in sample_questions.txt
"""
import json
import sys
from datetime import datetime
from pathlib import Path

from chunking import chunk_documents
from document_loader import load_documents
from llm_handler import answer
from retriever import retrieve
from vector_store import build_index

HERE = Path(__file__).parent
LOG_FILE = HERE / "logs" / "retrieval_logs.json"


def build() -> None:
    docs = load_documents()
    chunks = chunk_documents(docs, chunk_size=500, overlap=50)
    total = build_index(chunks)
    print(f"Indexed {len(chunks)} chunks from {len(docs)} documents ({total} in vector DB).\n")


def log(entry: dict) -> None:
    LOG_FILE.parent.mkdir(exist_ok=True)
    logs = json.loads(LOG_FILE.read_text(encoding="utf-8")) if LOG_FILE.exists() else []
    logs.append(entry)
    LOG_FILE.write_text(json.dumps(logs, indent=2, ensure_ascii=False), encoding="utf-8")


def ask(question: str) -> dict:
    """Retrieve -> show chunks -> generate grounded answer -> log."""
    chunks = retrieve(question, k=3)
    print(f"Q: {question}")
    print("Retrieved chunks:" if chunks else "Retrieved chunks: none passed the relevance threshold")
    for i, c in enumerate(chunks, 1):
        preview = c["text"][:150].replace("\n", " ")
        print(f"  {i}. [{c['source']}] distance={c['distance']}  {preview}...")
    reply = answer(question, chunks)
    print(f"Answer: {reply}\n" + "-" * 70)
    entry = {"timestamp": datetime.now().isoformat(timespec="seconds"), "question": question,
             "retrieved": chunks, "answer": reply}
    log(entry)
    return entry


if __name__ == "__main__":
    build()
    if "--batch" in sys.argv:
        questions = [q.strip() for q in (HERE / "sample_questions.txt").read_text(encoding="utf-8").splitlines() if q.strip()]
        results = [ask(q) for q in questions]
        (HERE / "sample_outputs" / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved {len(results)} answers to sample_outputs/results.json")
    else:
        print("Maintenance assistant. Ask a question, or 'quit' to exit.")
        while True:
            q = input("\nQuestion: ").strip()
            if q.lower() in {"quit", "exit"}:
                break
            if q:
                ask(q)
