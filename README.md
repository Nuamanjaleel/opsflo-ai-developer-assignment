# OpsFlo AI Developer Intern – Technical Assessment

Submission by **Nuaman M**.

## Selected tasks
| Group | Task | Folder |
|---|---|---|
| 1 | Task 1 – Intelligent Maintenance Agent (LLM + SQL) | `task-1-maintenance-agent/` |
| 2 | Task 4 – Retrieval-Based AI Assistant (RAG) | `task-4-rag-assistant/` |

## Tech stack
Python 3.10+, Groq LLM API, Pydantic, SQLite, ChromaDB, sentence-transformers (all-MiniLM-L6-v2)

## Setup
```bash
git clone <this repo>
cd opsflo-ai-developer-assignment
python -m venv venv
venv\Scripts\activate        # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env       # then put your GROQ_API_KEY in .env
```

## Run
See the README inside each task folder.

## Documentation
- `documentation/architecture.md`
- `documentation/assumptions.md`
- `documentation/tradeoffs.md`
- `documentation/production_improvements.md`
