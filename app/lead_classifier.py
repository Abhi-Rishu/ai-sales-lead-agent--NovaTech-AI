
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GOOGLE_API_KEY, GEMINI_MODEL
from app.schemas import LeadAnalysis, LeadResult
from app.prompts import LEAD_CLASSIFICATION_PROMPT


llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY
)


structured_llm = llm.with_structured_output(
    LeadAnalysis,
    method="json_schema"
)


classification_chain = (
    LEAD_CLASSIFICATION_PROMPT | structured_llm
)


def classify_lead(enquiry: str) -> LeadResult:

    if not enquiry.strip():
        raise ValueError("Customer enquiry cannot be empty")

    analysis = classification_chain.invoke(
        {"enquiry": enquiry}
    )

    if not isinstance(analysis, LeadAnalysis):
        raise ValueError("Invalid lead analysis response")

    total_score = (
        analysis.purchase_intent_score
        + analysis.requirement_score
        + analysis.budget_score
        + analysis.timeline_score
    )

    if total_score >= 80:
        category = "Hot"

    elif total_score >= 40:
        category = "Warm"

    else:
        category = "Cold"

    return LeadResult(
        **analysis.model_dump(),
        score=total_score,
        category=category
    )
