
from pydantic import BaseModel, Field
from typing import Literal


class LeadAnalysis(BaseModel):

    customer_requirement: str = Field(
        description="Customer's actual business requirement"
    )

    budget: str = Field(
        description="Customer budget or Not specified"
    )

    timeline: str = Field(
        description="Implementation timeline or Not specified"
    )

    purchase_intent_score: int = Field(
        ge=0,
        le=30,
        description="Purchase intent score out of 30"
    )

    requirement_score: int = Field(
        ge=0,
        le=25,
        description="Requirement clarity score out of 25"
    )

    budget_score: int = Field(
        ge=0,
        le=25,
        description="Budget availability score out of 25"
    )

    timeline_score: int = Field(
        ge=0,
        le=20,
        description="Purchase urgency score out of 20"
    )

    reasoning: str = Field(
        description="Brief evidence-based explanation"
    )

    recommended_action: str = Field(
        description="Recommended next step for the sales team"
    )


class LeadResult(LeadAnalysis):

    score: int = Field(ge=0, le=100)

    category: Literal["Hot", "Warm", "Cold"]
