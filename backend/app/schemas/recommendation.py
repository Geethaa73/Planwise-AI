from typing import Literal
from pydantic import BaseModel, Field

class RecommendationRequest(BaseModel):
    team_size: int = Field(ge=1, le=100)
    monthly_budget: float = Field(ge=0, le=10000)
    usage: Literal["light", "medium", "heavy"]
    goal: Literal["basics", "analytics", "collaboration", "automation"]
    support: Literal["community", "priority", "dedicated"]
