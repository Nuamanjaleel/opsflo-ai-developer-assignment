"""LLM instructions for classifying a maintenance complaint.

YOUR TASK (Nuaman):
- Write SYSTEM_PROMPT: tell the model it is an industrial maintenance assistant,
  list the 4 categories and 3 priorities with one-line rules for each,
  tell it to use "Unknown" instead of guessing, and to reply with ONLY a JSON
  object with keys: category, priority, reason.
- Priority rules to include (from the reference guide):
    High   = equipment stopped, electrical/safety hazard, serious overheating
    Medium = running but degraded (noise, vibration, wrong readings)
    Low    = minor, cosmetic or routine maintenance
"""

SYSTEM_PROMPT = """TODO"""
