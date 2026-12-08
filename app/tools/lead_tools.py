
from typing import Literal

from langchain_core.tools import tool

from app.models import Lead

from app.repository import (
    get_all_leads,
    get_lead_by_id,
    get_leads_by_category
)


def serialize_lead(lead: Lead) -> dict:

    return {
        "id": lead.id,
        "customer_name": lead.customer_name,
        "requirement": lead.customer_requirement,
        "budget": lead.budget,
        "timeline": lead.timeline,
        "category": lead.category,
        "score": lead.score,
        "priority": lead.priority,
        "status": lead.status,
        "created_at": lead.created_at.isoformat()
    }


@tool
def get_all_leads_tool() -> dict:
    """Retrieve all customer leads from the sales database."""

    leads = get_all_leads()

    return {
        "total_leads": len(leads),
        "leads": [
            serialize_lead(lead)
            for lead in leads[:50]
        ],
        "truncated": len(leads) > 50
    }


@tool
def get_lead_by_id_tool(lead_id: int) -> dict:
    """Retrieve customer lead details using a unique lead ID."""

    lead = get_lead_by_id(lead_id)

    if lead is None:

        return {
            "error": f"Lead ID {lead_id} not found"
        }

    return serialize_lead(lead)


@tool
def get_leads_by_category_tool(
    category: Literal["Hot", "Warm", "Cold"]
) -> dict:
    """Retrieve customer leads belonging to Hot, Warm or Cold categories."""

    leads = get_leads_by_category(category)

    return {
        "category": category,
        "total_leads": len(leads),
        "leads": [
            serialize_lead(lead)
            for lead in leads[:50]
        ],
        "truncated": len(leads) > 50
    }


@tool
def get_lead_statistics_tool() -> dict:
    """Calculate total leads, category counts, average score and highest scoring lead."""

    leads = get_all_leads()

    total = len(leads)

    hot = sum(
        lead.category == "Hot"
        for lead in leads
    )

    warm = sum(
        lead.category == "Warm"
        for lead in leads
    )

    cold = sum(
        lead.category == "Cold"
        for lead in leads
    )

    average_score = (
        round(
            sum(lead.score for lead in leads) / total,
            2
        )
        if total else 0
    )

    highest_lead = (
        max(leads, key=lambda lead: lead.score)
        if leads else None
    )

    return {
        "total_leads": total,
        "hot_leads": hot,
        "warm_leads": warm,
        "cold_leads": cold,
        "average_score": average_score,
        "highest_scoring_lead": (
            serialize_lead(highest_lead)
            if highest_lead else None
        )
    }


@tool
def get_followup_message_tool(lead_id: int) -> dict:
    """Retrieve the saved AI-generated follow-up draft for a specific lead ID."""

    lead = get_lead_by_id(lead_id)

    if lead is None:

        return {
            "error": f"Lead ID {lead_id} not found"
        }

    return {
        "lead_id": lead.id,
        "customer_name": lead.customer_name,
        "category": lead.category,
        "followup_message": lead.followup_message
    }


LEAD_TOOLS = [
    get_all_leads_tool,
    get_lead_by_id_tool,
    get_leads_by_category_tool,
    get_lead_statistics_tool,
    get_followup_message_tool
]
