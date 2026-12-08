
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    DateTime,
    CheckConstraint,
    func
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Lead(Base):

    __tablename__ = "leads"

    __table_args__ = (
        CheckConstraint(
            "score BETWEEN 0 AND 100",
            name="check_lead_score"
        ),
        CheckConstraint(
            "category IN ('Hot', 'Warm', 'Cold')",
            name="check_lead_category"
        ),
        CheckConstraint(
            "priority IN ('High', 'Medium', 'Low')",
            name="check_lead_priority"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    customer_name: Mapped[str] = mapped_column(
        String(150)
    )

    customer_email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    enquiry: Mapped[str] = mapped_column(Text)

    customer_requirement: Mapped[str] = mapped_column(Text)

    budget: Mapped[str] = mapped_column(String(255))

    timeline: Mapped[str] = mapped_column(String(255))

    purchase_intent_score: Mapped[int] = mapped_column(Integer)

    requirement_score: Mapped[int] = mapped_column(Integer)

    budget_score: Mapped[int] = mapped_column(Integer)

    timeline_score: Mapped[int] = mapped_column(Integer)

    score: Mapped[int] = mapped_column(Integer)

    category: Mapped[str] = mapped_column(
        String(10),
        index=True
    )

    priority: Mapped[str] = mapped_column(String(10))

    reasoning: Mapped[str] = mapped_column(Text)

    recommended_action: Mapped[str] = mapped_column(Text)

    sales_strategy: Mapped[str] = mapped_column(Text)

    followup_message: Mapped[str] = mapped_column(Text)

    status: Mapped[str] = mapped_column(
        String(20),
        default="New"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )


class KnowledgeChunk(Base):

    __tablename__ = "knowledge_chunks"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    source: Mapped[str] = mapped_column(
        String(255),
        index=True
    )

    chunk_index: Mapped[int] = mapped_column(
        Integer
    )

    content: Mapped[str] = mapped_column(
        Text
    )

    embedding: Mapped[list[float]] = mapped_column(
        JSONB
    )

    embedding_model: Mapped[str] = mapped_column(
        String(100)
    )

    embedding_dimension: Mapped[int] = mapped_column(
        Integer
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
