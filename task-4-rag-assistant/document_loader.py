"""Loads every .txt document from the documents/ folder, keeping its file name as metadata."""
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "documents"


def load_documents(folder: Path = DOCS_DIR) -> list[dict]:
    """Return [{"text": ..., "source": "file.txt"}, ...] for every .txt file."""
    docs = []
    for file in sorted(folder.glob("*.txt")):
        text = file.read_text(encoding="utf-8").strip()
        if text:
            docs.append({"text": text, "source": file.name})
    return docs
