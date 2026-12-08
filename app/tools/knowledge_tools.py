
from langchain_core.tools import tool

from app.services.vector_store import similarity_search


@tool
def search_product_knowledge(query: str) -> dict:
    """
    Search the company knowledge base for product
    features, pricing, implementation timelines,
    customer support, discounts and company policies.
    """

    results = similarity_search(
        query=query,
        top_k=3
    )

    if not results:
        return {
            "found": False,
            "message": "No knowledge documents found.",
            "results": []
        }

    return {
        "found": True,
        "query": query,
        "results": [
            {
                "source": result["source"],
                "chunk_index": result["chunk_index"],
                "content": result["content"],
                "similarity": round(
                    result["similarity"], 4
                )
            }
            for result in results
        ]
    }
