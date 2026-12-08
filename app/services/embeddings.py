
from google import genai
from google.genai import types

from app.config import (
    GOOGLE_API_KEY,
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSION
)


client = genai.Client(
    api_key=GOOGLE_API_KEY
)


def generate_embedding(
    text: str,
    task_type: str = "RETRIEVAL_DOCUMENT"
) -> list[float]:

    if not text.strip():
        raise ValueError("Text cannot be empty")

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=EMBEDDING_DIMENSION
        )
    )

    if not response.embeddings:
        raise ValueError("No embedding generated")

    embedding = response.embeddings[0].values

    if embedding is None:
        raise ValueError("Embedding is empty")

    if len(embedding) != EMBEDDING_DIMENSION:
        raise ValueError("Unexpected embedding dimension")

    return list(embedding)


def embed_document(text: str) -> list[float]:

    return generate_embedding(
        text,
        task_type="RETRIEVAL_DOCUMENT"
    )


def embed_query(query: str) -> list[float]:

    return generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )
