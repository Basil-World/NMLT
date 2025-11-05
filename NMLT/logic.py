# logic.py
from pydantic import BaseModel, Field
from typing import Optional

# 1. The Validation Contract
class PromptInputs(BaseModel):
    """Defines exactly what data NMLT accepts."""
    goal: str = Field(..., min_length=2, max_length=100)
    topic: str = Field(..., min_length=2, max_length=100)
    tone: str = Field(..., min_length=2, max_length=50)
    audience: str = Field(..., min_length=2, max_length=100)
    style: str = Field(..., min_length=2, max_length=50)
    platform: str = Field(..., min_length=2, max_length=50)
    output_type: str = Field(..., min_length=2, max_length=50)
    length: str = Field(..., min_length=2, max_length=50)
    persona: str = Field(..., min_length=2, max_length=100)
    # Optional fields need a default value if left empty
    constraints: Optional[str] = Field(default="None", max_length=300)
    reference: Optional[str] = Field(default="None", max_length=300)

# 2. The Core NMLT Engine
def generate_nmlt_prompt(data: PromptInputs) -> str:
    """
    Takes validated data and returns the final NMLT prompt.
    """
    template = (
        f"Act as a world-class {data.persona}.\n\n"
        f"I need you to create a {data.length} {data.output_type} about {data.topic}. "
        f"The specific goal is to {data.goal}, targeting an audience of {data.audience}.\n\n"
        f"Please maintain a {data.tone} tone and structure it in a {data.style} style. "
        f"This will be used for {data.platform}.\n\n"
        f"### IMPORTANT CONSTRAINTS:\n{data.constraints}\n\n"
        f"### REFERENCE INSPIRATION:\n{data.reference}"
    )
    return template