"""Structured output schema for a classified maintenance complaint.

YOUR TASK (Nuaman):
- Define a Pydantic model called `ComplaintResult` with these fields:
    complaint: str
    category: only one of "Electrical", "Mechanical", "Sensor", "Unknown"
    priority: only one of "Low", "Medium", "High"
    reason: str   (one short sentence explaining the decision)
- Hint: `from typing import Literal` lets a field accept only fixed values,
  e.g. Literal["Low", "Medium", "High"]. Pydantic will reject anything else.
"""
from typing import Literal
from pydantic import BaseModel

# TODO: write ComplaintResult here
