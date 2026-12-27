"""Structured output schema for a classified maintenance complaint.

Pydantic validates the LLM's answer: if the model returns a category or
priority outside the allowed values, a ValidationError is raised instead of
bad data silently reaching the database.
"""
from typing import Literal

from pydantic import BaseModel, Field

Category = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
Priority = Literal["Low", "Medium", "High"]


class ComplaintResult(BaseModel):
    complaint: str = Field(min_length=1, description="Original complaint text")
    category: Category
    priority: Priority
    reason: str = Field(description="One short sentence explaining the decision")


if __name__ == "__main__":
    # Quick self-test: the first line is valid, the second must be rejected.
    print(ComplaintResult(complaint="test", category="Sensor", priority="High", reason="x"))
    try:
        ComplaintResult(complaint="test", category="Banana", priority="High", reason="x")
    except Exception as e:
        print("Rejected as expected:", type(e).__name__)
