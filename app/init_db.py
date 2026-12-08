
from app.models import Lead, KnowledgeChunk
from sqlalchemy import text

from app.database import engine, Base
from app.models import Lead


def initialize_database():

    print("Connecting to PostgreSQL...")

    with engine.connect() as connection:

        connection.execute(text("SELECT 1"))

        print("PostgreSQL connection successful.")

    print("Creating database tables...")

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully.")


if __name__ == "__main__":
    initialize_database()
