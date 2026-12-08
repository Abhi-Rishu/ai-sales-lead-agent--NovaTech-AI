
from pathlib import Path

from sqlalchemy import delete

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from app.database import SessionLocal
from app.models import KnowledgeChunk

from app.config import (
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSION
)

from app.services.embeddings import embed_document


BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_DIR = (
    BASE_DIR / "data" / "knowledge_base"
)


def ingest_knowledge():

    files = sorted(KNOWLEDGE_DIR.glob("*.txt"))

    if not files:

        print("No knowledge documents found.")

        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )

    records = []

    for file in files:

        print(f"\nProcessing: {file.name}")

        content = file.read_text(
            encoding="utf-8"
        )

        chunks = splitter.split_text(content)

        for index, chunk in enumerate(chunks):

            print(
                f"Generating embedding "
                f"{index + 1}/{len(chunks)}..."
            )

            vector = embed_document(
                f"Source: {file.stem}\n\n{chunk}"
            )

            record = KnowledgeChunk(
                source=file.name,
                chunk_index=index,
                content=chunk,
                embedding=vector,
                embedding_model=EMBEDDING_MODEL,
                embedding_dimension=EMBEDDING_DIMENSION
            )

            records.append(record)

    if not records:

        print("No valid text chunks generated.")

        return

    with SessionLocal.begin() as session:

        # Replace existing chunks for imported files

        session.execute(
            delete(KnowledgeChunk).where(
                KnowledgeChunk.source.in_(
                    [file.name for file in files]
                )
            )
        )

        session.add_all(records)

    print("\n" + "=" * 60)
    print("KNOWLEDGE INGESTION COMPLETED")
    print("=" * 60)

    print(f"Documents processed: {len(files)}")
    print(f"Total chunks stored: {len(records)}")
    print(f"Embedding model: {EMBEDDING_MODEL}")
    print(f"Dimensions: {EMBEDDING_DIMENSION}")


if __name__ == "__main__":
    ingest_knowledge()
