# Architecture

## Task 1 – Intelligent Maintenance Agent
```mermaid
flowchart LR
    A[User complaint<br/>CLI or batch file] --> B[classifier.py<br/>Groq LLM, JSON mode, temp 0]
    P[prompt.py<br/>category + priority rules] --> B
    B --> C{models.py<br/>Pydantic validation}
    C -- valid --> D[Structured JSON]
    C -- invalid / API error --> F[Fallback: Unknown / Medium<br/>needs manual review]
    F --> D
    D --> E[(SQLite<br/>maintenance_complaints)]
    D --> G[Printed + sample_outputs/results.json]
```

## Task 4 – RAG Assistant
```mermaid
flowchart LR
    subgraph Ingestion
      D1[documents/*.txt] --> L[document_loader.py] --> C[chunking.py<br/>500 chars, 50 overlap]
      C --> E[all-MiniLM-L6-v2<br/>embeddings] --> V[(ChromaDB<br/>persistent, cosine)]
    end
    subgraph Question answering
      Q[Question] --> QE[Same embedding model] --> R[retriever.py<br/>top-3 + distance threshold]
      V --> R
      R -- no relevant chunks --> N[Fixed reply: not enough information<br/>LLM not called]
      R -- relevant chunks --> G[llm_handler.py<br/>context-only prompt, cites sources]
      G --> O[Answer + retrieved chunks<br/>printed and logged]
    end
```
