# Task 4 – Retrieval-Based AI Assistant (RAG)

Answers maintenance questions using only a small knowledge base of 5 maintenance documents. It shows the retrieved chunks for every answer and refuses questions the documents do not cover.

## Flow
```
Ingestion:  documents/*.txt -> document_loader.py -> chunking.py (500 chars, 50 overlap)
            -> vector_store.py (all-MiniLM-L6-v2 embeddings -> ChromaDB, persistent)
Question:   question -> retriever.py (top-3 by cosine distance, relevance gate)
            -> llm_handler.py (Groq, context-only prompt, cites sources)
            -> answer + retrieved chunks printed and logged to logs/retrieval_logs.json
```

## Files
| File | Responsibility |
|---|---|
| `document_loader.py` | Reads every `.txt` in `documents/`, keeps the file name as metadata |
| `chunking.py` | Paragraph-aware chunking with overlap |
| `vector_store.py` | Local embeddings + persistent ChromaDB collection (`upsert`, so re-runs do not duplicate) |
| `retriever.py` | Top-k similarity search plus a distance threshold that drops off-topic matches |
| `llm_handler.py` | Grounded prompt; returns a fixed "not enough information" reply without calling the LLM when nothing relevant is retrieved |
| `main.py` | Builds the index, prints retrieved chunks, answers, logs |

## Knowledge base
Five self-created sample documents (conveyor maintenance, motor troubleshooting, sensor calibration, safety procedures, preventive maintenance schedule), written as separate topics so retrieval can be shown choosing the right source.

## Run
```bash
cd task-4-rag-assistant
python main.py            # interactive
python main.py --batch    # 10 sample questions -> sample_outputs/results.json
```
The first run downloads the embedding model (~90 MB) once.

## Design decisions
- **Chunk size 500 / overlap 50**: the documents are short, sectioned manuals; 500 characters keeps one topic per chunk, and the overlap keeps sentences that cross a boundary readable.
- **all-MiniLM-L6-v2**: free, runs locally, fast on CPU, strong for short English text. The same model embeds documents and questions.
- **ChromaDB**: simple, local and persistent, with metadata support, so no external service is needed.
- **Two layers against hallucination**: (1) a distance threshold, so off-topic questions get no context and the LLM is not called at all; (2) a prompt that only allows answers from the context and requires source citations.
- **temperature 0** for consistent answers.

## Sample output
See `sample_outputs/results.json` and `logs/retrieval_logs.json`.
