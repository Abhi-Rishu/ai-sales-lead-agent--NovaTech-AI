
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)


LeadCategory = Literal["Hot", "Warm", "Cold"]

LeadStatus = Literal[
    "New",
    "Contacted",
    "Qualified",
    "Converted",
    "Lost"
]


class LeadCreateRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    customer_name: str = Field(
        min_length=2,
        max_length=150
    )

    customer_email: str | None = Field(
        default=None,
        max_length=255
    )

    enquiry: str = Field(
        min_length=10,
        max_length=5000
    )


class LeadResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int
    customer_name: str
    customer_email: str | None
    enquiry: str
    customer_requirement: str
    budget: str
    timeline: str

    purchase_intent_score: int
    requirement_score: int
    budget_score: int
    timeline_score: int

    score: int
    category: LeadCategory
    priority: str
    reasoning: str
    recommended_action: str
    sales_strategy: str
    followup_message: str
    status: LeadStatus
    created_at: datetime


class LeadCreateResponse(BaseModel):

    message: str

    lead: LeadResponse

    knowledge_sources: list[str]


class LeadStatusUpdate(BaseModel):

    status: LeadStatus


class ChatRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    question: str = Field(
        min_length=1,
        max_length=3000
    )


class ChatResponse(BaseModel):

    answer: str

    tools_used: list[str]


class KnowledgeSearchRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    query: str = Field(
        min_length=1,
        max_length=2000
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10
    )


class KnowledgeSearchResult(BaseModel):

    source: str
    chunk_index: int
    content: str
    similarity: float
