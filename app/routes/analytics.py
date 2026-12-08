
from fastapi import APIRouter

from app.repository import get_all_leads


router = APIRouter(
    prefix="/api/analytics",
    tags=["Sales Analytics"]
)


@router.get("")
def get_analytics():

    leads = get_all_leads()

    total = len(leads)

    category_counts = {
        "Hot": 0,
        "Warm": 0,
        "Cold": 0
    }

    status_counts = {
        "New": 0,
        "Contacted": 0,
        "Qualified": 0,
        "Converted": 0,
        "Lost": 0
    }

    for lead in leads:

        category_counts[lead.category] += 1

        status_counts[lead.status] += 1

    average_score = (
        round(
            sum(lead.score for lead in leads) / total,
            2
        )
        if total else 0
    )

    conversion_rate = (
        round(
            status_counts["Converted"] / total * 100,
            2
        )
        if total else 0
    )

    return {
        "total_leads": total,
        "average_score": average_score,
        "category_distribution": category_counts,
        "status_distribution": status_counts,
        "conversion_rate": conversion_rate
    }
