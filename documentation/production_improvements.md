# Production improvements

## Task 1 – Intelligent Maintenance Agent
- Expose the agent through a REST API (FastAPI) with authentication, so plant systems and mobile apps can submit complaints.
- Move from SQLite to PostgreSQL, add indexes on category, priority and created_at, and keep an audit log.
- Add equipment ID, location and reporter fields, and route High-priority complaints to the on-call technician automatically (SMS, email or ticketing system).
- Require human confirmation for High-priority or Unknown classifications.
- Build an evaluation set of labelled complaints and track classification accuracy over time; add retries with backoff and rate limiting for the LLM API.

## Task 4 – RAG Assistant
- Support PDF and scanned manuals (OCR) and add document versioning, so answers always come from the current manual.
- Use hybrid retrieval (BM25 + embeddings) and a re-ranker to improve ranking; for example, the LOTO safety chunk ranked third for "What should I do before starting any repair?" when it should rank first.
- Tune the relevance threshold on a larger labelled question set and add an automated evaluation of grounding and answer quality.
- Add a check that every cited source was actually retrieved, and show citations as links to the exact manual section.
- Cache embeddings and answers, add monitoring and logging dashboards, and serve it through an authenticated API or chat interface.
