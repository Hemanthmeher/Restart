from pydantic import BaseModel
from typing import List, Dict

class EvaluationResponse(BaseModel):
    overall_score: float
    transcript: str
    breakdown: Dict[str, float]
    metrics: Dict[str, float]
    feedback: Dict[str, List[str]]