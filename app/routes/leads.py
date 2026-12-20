
from fastapi import APIRouter, HTTPException
from app.rate_limiter import check_ai_rate_limit

from app.api_schemas import (
    LeadCreateRequest,
    LeadCreateResponse,
    LeadResponse,
    LeadStatusUpdate,
    LeadCategory
)

from app.agents.graph import sales_agent

from app.repository import (
    save_lead,
    get_all_leads,
    get_lead_by_id,
    get_leads_by_category,
    update_lead_status
)


router = APIRouter(
    prefix="/api/leads",
    tags=["Lead Management"]
)


# Create a new lead

@router.post(
    "",
    response_model=LeadCreateResponse,
    status_code=201
)
def create_lead(request: LeadCreateRequest):

    check_ai_rate_limit()

    result = sales_agent.invoke(
        {
            "enquiry": request.enquiry
        }
    )

    lead_id = save_lead(
        customer_name=request.customer_name,
        customer_email=request.customer_email or None,
        result=result
    )

    lead = get_lead_by_id(lead_id)

    if lead is None:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve saved lead."
        )

    return {
        "message": "Lead processed and saved successfully.",
        "lead": lead,
        "knowledge_sources": result.get(
            "knowledge_sources", []
        )
    }


# Retrieve all leads or filter by category

@router.get(
    "",
    response_model=list[LeadResponse]
)
def list_leads(
    category: LeadCategory | None = None
):

    if category:
        return get_leads_by_category(category)

    return get_all_leads()


# Retrieve a specific lead

@router.get(
    "/{lead_id}",
    response_model=LeadResponse
)
def retrieve_lead(lead_id: int):

    lead = get_lead_by_id(lead_id)

    if lead is None:

        raise HTTPException(
            status_code=404,
            detail="Lead not found."
        )

    return lead


# Update lead status

@router.patch(
    "/{lead_id}/status",
    response_model=LeadResponse
)
def change_status(
    lead_id: int,
    request: LeadStatusUpdate
):

    success = update_lead_status(
        lead_id=lead_id,
        new_status=request.status
    )

    if not success:

        raise HTTPException(
            status_code=404,
            detail="Lead not found."
        )

    return get_lead_by_id(lead_id)
