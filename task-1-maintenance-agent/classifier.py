"""Calls the LLM (Groq) and returns a validated ComplaintResult.

YOUR TASK (Nuaman):
1. Load GROQ_API_KEY from .env (python-dotenv) and create a Groq client.
2. Write `classify_complaint(complaint: str) -> ComplaintResult`:
   - send SYSTEM_PROMPT + the complaint to the model
   - ask for JSON output: response_format={"type": "json_object"}
   - json.loads() the reply, add the complaint text, and build ComplaintResult(**data)
   - if the JSON is invalid or Pydantic raises ValidationError, return a safe fallback:
     category "Unknown", priority "Medium", reason explaining the failure.
Model suggestion: "llama-3.3-70b-versatile" (check the Groq console for current models).
"""
