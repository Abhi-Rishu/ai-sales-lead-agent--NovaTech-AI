
from fastapi import APIRouter

from app.api_schemas import (
    KnowledgeSearchRequest,
    KnowledgeSearchResult
)

from app.services.vector_store import (
    similarity_search
)


router = APIRouter(
    prefix="/api/knowledge",
    tags=["Product Knowledge"]
)


@router.post(
    "/search",
    response_model=list[KnowledgeSearchResult]
)
def search_knowledge(
    request: KnowledgeSearchRequest
):

    return similarity_search(
        query=request.query,
        top_k=request.top_k
    )
