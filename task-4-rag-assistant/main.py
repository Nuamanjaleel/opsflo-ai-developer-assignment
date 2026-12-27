"""CLI: build the index once, then answer questions.

YOUR TASK (Nuaman):
- On start: load -> chunk -> build_index (print how many chunks were indexed)
- Loop: ask a question, retrieve chunks, PRINT each retrieved chunk
  (source + distance + first 150 chars), then print the answer.
- Append every Q&A to logs/retrieval_logs.json:
  {"timestamp", "question", "retrieved": [...], "answer"}
- Bonus: `--batch` runs sample_questions.txt and saves sample_outputs/results.json
"""
