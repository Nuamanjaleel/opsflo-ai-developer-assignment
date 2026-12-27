# Assumptions

## Task 1 – Intelligent Maintenance Agent
- Every complaint belongs to exactly one category; mixed complaints (e.g. an overheating motor with a burning smell) take the category of the most likely root cause.
- Priority reflects safety risk and production impact: stopped equipment or a safety hazard is High; degraded but running equipment is Medium; cosmetic or routine issues are Low.
- Vague complaints ("something is wrong") are classified as Unknown rather than guessed.
- Cosmetic issues with no clear fault type (e.g. peeling paint) are classified as Unknown / Low. This is a judgement call; Mechanical / Low would also be defensible.
- If the LLM is unavailable or returns invalid output, the complaint is still stored as Unknown / Medium and flagged for manual review, so no report is lost.
- SQLite is sufficient for a single-user demonstration.

## Task 4 – RAG Assistant
- The knowledge base is the five sample documents in `documents/`, written for this assignment; they are treated as the only source of truth.
- Questions are in English and about maintenance topics covered by the documents.
- A cosine distance above 0.65 means a chunk is not relevant enough to use. This threshold was chosen by checking the 10 sample questions: relevant chunks scored 0.15–0.62, off-topic questions scored above it.
- If no chunk passes the threshold, the assistant refuses without calling the LLM.
