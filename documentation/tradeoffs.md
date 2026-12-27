# Trade-offs

| Decision | Alternative | Why this choice |
|---|---|---|
| LLM classification (Task 1) | Keyword rules | Handles different wordings of the same fault; rules miss synonyms. Cost: an API call per complaint and some non-determinism, reduced with temperature 0 and Pydantic validation. |
| Pydantic `Literal` validation | Trusting the LLM output | Guarantees only allowed categories and priorities reach the database. |
| Fallback to Unknown / Medium | Raising an error | No complaint is lost when the API fails; the record is flagged for manual review instead. |
| SQLite | PostgreSQL | Zero setup and file-based; enough for a demo. Not suited to many concurrent writers. |
| Groq API (`openai/gpt-oss-120b`) | OpenAI / local model | Fast, free tier, supports JSON mode. The model name is configurable with `GROQ_MODEL` in `.env`. |
| all-MiniLM-L6-v2 embeddings | OpenAI embeddings | Free, runs locally on CPU, no data leaves the machine. Lower quality than large embedding models on complex text. |
| ChromaDB (local, persistent) | Pinecone, FAISS | No external service, keeps metadata with vectors, persists between runs. Not built for very large scale. |
| Custom paragraph chunker | LangChain text splitter | Few dependencies and easy to explain; respects paragraph boundaries. LangChain offers more splitting strategies. |
| Distance threshold + grounded prompt | Prompt only | The threshold stops off-topic questions before the LLM is called, so it cannot invent an answer; the prompt alone cannot guarantee that. The threshold may need re-tuning for a larger corpus. |
| CLI interface | Web UI / API | The tasks need no frontend; a CLI keeps the focus on functionality. |
