
from sqlalchemy import select

from app.database import SessionLocal
from app.models import Lead
from app.agents.state import AgentState


# CREATE operation

def save_lead(
    customer_name: str,
    customer_email: str | None,
    result: AgentState
) -> int:

    analysis = result["analysis"]

    lead = Lead(
        customer_name=customer_name,
        customer_email=customer_email,
        enquiry=result["enquiry"],
        customer_requirement=analysis.customer_requirement,
        budget=analysis.budget,
        timeline=analysis.timeline,
        purchase_intent_score=analysis.purchase_intent_score,
        requirement_score=analysis.requirement_score,
        budget_score=analysis.budget_score,
        timeline_score=analysis.timeline_score,
        score=analysis.score,
        category=analysis.category,
        priority=result["priority"],
        reasoning=analysis.reasoning,
        recommended_action=analysis.recommended_action,
        sales_strategy=result["sales_strategy"],
        followup_message=result["followup_message"],
        status="New"
    )

    with SessionLocal.begin() as session:

        session.add(lead)

        session.flush()

        lead_id = lead.id

    return lead_id


# READ operation - Get all leads

def get_all_leads() -> list[Lead]:

    with SessionLocal() as session:

        statement = select(Lead).order_by(
            Lead.created_at.desc()
        )

        return list(
            session.scalars(statement).all()
        )


# READ operation - Search by ID

def get_lead_by_id(lead_id: int) -> Lead | None:

    with SessionLocal() as session:

        return session.get(Lead, lead_id)


# READ operation - Filter by category

def get_leads_by_category(
    category: str
) -> list[Lead]:

    with SessionLocal() as session:

        statement = (
            select(Lead)
            .where(Lead.category == category)
            .order_by(Lead.score.desc())
        )

        return list(
            session.scalars(statement).all()
        )


# UPDATE operation - Change lead status

def update_lead_status(
    lead_id: int,
    new_status: str
) -> bool:

    allowed_statuses = [
        "New",
        "Contacted",
        "Qualified",
        "Converted",
        "Lost"
    ]

    if new_status not in allowed_statuses:

        raise ValueError("Invalid lead status")

    with SessionLocal.begin() as session:

        lead = session.get(Lead, lead_id)

        if lead is None:

            return False

        lead.status = new_status

    return True
