
from typing import TypedDict, Literal, NotRequired

from app.schemas import LeadResult


class AgentState(TypedDict):

    enquiry: str

    analysis: NotRequired[LeadResult]

    priority: NotRequired[
        Literal["High", "Medium", "Low"]
    ]

    sales_strategy: NotRequired[str]

    knowledge_context: NotRequired[str]

    knowledge_sources: NotRequired[list[str]]

    followup_message: NotRequired[str]
