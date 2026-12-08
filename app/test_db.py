
from sqlalchemy import text
from app.database import engine


def test_connection():

    try:

        with engine.connect() as connection:

            version = connection.execute(
                text("SELECT version()")
            ).scalar()

            database = connection.execute(
                text("SELECT current_database()")
            ).scalar()

            print("=" * 60)
            print("DATABASE CONNECTION SUCCESSFUL")
            print("=" * 60)

            print(f"Database: {database}")
            print(f"PostgreSQL Version: {version}")
            print("Driver: pg8000")
            print("ORM: SQLAlchemy")

    except Exception as error:

        print("Database connection failed.")
        print(f"Error: {error}")


if __name__ == "__main__":
    test_connection()
