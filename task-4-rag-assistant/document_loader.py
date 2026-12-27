"""Loads every .txt file from documents/ with its file name as metadata.

YOUR TASK (Nuaman):
- `load_documents(folder="documents") -> list[dict]`
  each item: {"text": <file contents>, "source": <file name>}
- Hint: pathlib.Path(folder).glob("*.txt") and .read_text(encoding="utf-8")
"""
