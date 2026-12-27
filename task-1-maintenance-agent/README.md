# Task 1 – Intelligent Maintenance Agent (LLM + SQL)

Takes a natural-language maintenance complaint, classifies it into a **category** (Electrical, Mechanical, Sensor, Unknown) and a **priority** (Low, Medium, High) with an LLM, validates the result with Pydantic, prints it as JSON and stores it in SQLite.

## Flow
```
complaint (text) -> classifier.py (Groq LLM, JSON mode, temperature 0)
                 -> models.py (Pydantic validation: only allowed values)
                 -> JSON output -> database.py (SQLite insert) -> confirmation
```

## Files
| File | Responsibility |
|---|---|
| `main.py` | Entry point: interactive mode, `--batch`, `--show` |
| `prompt.py` | System prompt with category and priority rules |
| `classifier.py` | Calls the LLM, parses JSON, validates, falls back safely on errors |
| `models.py` | `ComplaintResult` Pydantic schema (Literal types restrict values) |
| `database.py` | Creates the `maintenance_complaints` table, inserts and reads rows |

## Run
From the repo root, after setup (see main README):
```bash
cd task-1-maintenance-agent
python main.py            # type complaints interactively
python main.py --batch    # run all 10 sample complaints -> sample_outputs/results.json
python main.py --show     # list everything stored in the database
```

## Design decisions
- **LLM instead of keyword rules**: users describe the same fault in many ways ("burning smell", "smoke from panel"); keyword rules miss these.
- **Never trust the LLM output**: `Literal` types reject any category or priority outside the allowed sets.
- **Safe fallback**: if the API fails or returns invalid output, the complaint is still stored as `Unknown / Medium` with a reason saying it needs manual review, so no complaint is lost.
- **Parameterised SQL** (`?` placeholders) to prevent SQL injection.
- **temperature 0** for consistent classifications.

## Sample input and output
See `sample_inputs/complaints.txt` and `sample_outputs/results.json`.
