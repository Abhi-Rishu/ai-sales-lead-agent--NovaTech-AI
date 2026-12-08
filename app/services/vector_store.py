
import numpy as np

from sqlalchemy import select

from app.database import SessionLocal
from app.models import KnowledgeChunk

from app.config import (
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSION
)

from app.services.embeddings import embed_query


def cosine_similarity(
    vector_a: list[float],
    vector_b: list[float]
) -> float:

    a = np.asarray(vector_a, dtype=np.float64)
    b = np.asarray(vector_b, dtype=np.float64)

    if a.shape != b.shape:
        raise ValueError("Vector dimensions do not match")

    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("Invalid vector values")

    denominator = (
        np.linalg.norm(a)
        * np.linalg.norm(b)
    )

    if denominator == 0:
        return 0.0

    similarity = np.dot(a, b) / denominator

    return float(np.clip(similarity, -1.0, 1.0))


def similarity_search(
    query: str,
    top_k: int = 3
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty")

    if not 1 <= top_k <= 10:
        raise ValueError("top_k must be between 1 and 10")

    with SessionLocal() as session:

        statement = select(KnowledgeChunk).where(
            KnowledgeChunk.embedding_model
            == EMBEDDING_MODEL,

            KnowledgeChunk.embedding_dimension
            == EMBEDDING_DIMENSION
        )

        chunks = list(
            session.scalars(statement).all()
        )

    if not chunks:
        return []

    query_vector = embed_query(query)

    results = []

    for chunk in chunks:

        score = cosine_similarity(
            query_vector,
            chunk.embedding
        )

        results.append(
            {
                "source": chunk.source,
                "chunk_index": chunk.chunk_index,
                "content": chunk.content,
                "similarity": score
            }
        )

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]
