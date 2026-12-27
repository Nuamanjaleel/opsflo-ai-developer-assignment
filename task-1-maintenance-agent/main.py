"""Entry point: read a complaint, classify it, print JSON, store it in SQLite.

YOUR TASK (Nuaman):
- call init_db() once
- loop: input("Enter maintenance complaint (or 'quit'): ")
- skip empty input
- result = classify_complaint(text)
- print(result.model_dump_json(indent=2))
- row_id = save_result(result); print a confirmation with the row id
- bonus: a `--batch` option that runs every line of sample_inputs/complaints.txt
  and writes the outputs to sample_outputs/results.json
"""
