"""Intelligent Maintenance Agent - command line entry point.

Usage:
    python main.py            interactive mode: type complaints one by one
    python main.py --batch    classify every line of sample_inputs/complaints.txt
    python main.py --show     print everything stored in the database
"""
import json
import sys
from pathlib import Path

from classifier import classify_complaint
from database import fetch_all, init_db, save_result

HERE = Path(__file__).parent


def process(text: str) -> dict:
    """Full pipeline for one complaint: classify -> validate -> JSON -> store."""
    result = classify_complaint(text)
    row_id = save_result(result)
    output = {"id": row_id, **result.model_dump()}
    print(json.dumps(output, indent=2))
    return output


def run_batch() -> None:
    lines = (HERE / "sample_inputs" / "complaints.txt").read_text(encoding="utf-8").splitlines()
    outputs = [process(line.strip()) for line in lines if line.strip()]
    out_file = HERE / "sample_outputs" / "results.json"
    out_file.write_text(json.dumps(outputs, indent=2), encoding="utf-8")
    print(f"\nSaved {len(outputs)} results to {out_file.relative_to(HERE)}")


def run_interactive() -> None:
    print("Intelligent Maintenance Agent. Type a complaint, or 'quit' to exit.")
    while True:
        text = input("\nComplaint: ").strip()
        if text.lower() in {"quit", "exit"}:
            break
        if not text:
            print("Please enter a complaint.")
            continue
        process(text)
        print("Stored in database/maintenance.db")


if __name__ == "__main__":
    init_db()
    if "--batch" in sys.argv:
        run_batch()
    elif "--show" in sys.argv:
        print(json.dumps(fetch_all(), indent=2))
    else:
        run_interactive()
