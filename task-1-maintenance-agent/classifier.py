"""Sends a complaint to the LLM (Groq) and returns a validated ComplaintResult."""
import json
import os
import re

from dotenv import find_dotenv, load_dotenv
from groq import Groq
from pydantic import ValidationError

from models import ComplaintResult
from prompt import SYSTEM_PROMPT

load_dotenv(find_dotenv())  # finds the .env file in the repo root
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

_client = None


def _get_client() -> Groq:
    """Create the Groq client once and reuse it."""
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY is missing. Add it to the .env file.")
        _client = Groq(api_key=api_key)
    return _client


def _extract_json(text: str) -> dict:
    """Parse the model reply. If extra text surrounds the JSON, keep only the {...} part."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            raise
        return json.loads(match.group(0))


def _fallback(complaint: str, why: str) -> ComplaintResult:
    """Safe result used when the LLM call or validation fails."""
    return ComplaintResult(complaint=complaint, category="Unknown", priority="Medium",
                           reason=f"Automatic fallback: {why}. Needs manual review.")


def classify_complaint(complaint: str) -> ComplaintResult:
    """Classify one complaint into a category and priority."""
    try:
        response = _get_client().chat.completions.create(
            model=MODEL,
            temperature=0,  # same input -> same answer as far as possible
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": complaint},
            ],
        )
        data = _extract_json(response.choices[0].message.content)
        data["complaint"] = complaint
        return ComplaintResult(**data)  # Pydantic rejects invalid category/priority
    except (json.JSONDecodeError, ValidationError) as e:
        return _fallback(complaint, f"invalid model output ({type(e).__name__})")
    except Exception as e:  # network/API problems
        return _fallback(complaint, f"LLM call failed ({type(e).__name__})")
