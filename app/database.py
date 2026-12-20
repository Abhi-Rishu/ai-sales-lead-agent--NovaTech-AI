import ssl

from sqlalchemy import create_engine, URL

from sqlalchemy.orm import (
    sessionmaker,
    DeclarativeBase
)

from app.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    DB_SSL
)


if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is missing")


DATABASE_URL = URL.create(
    drivername="postgresql+pg8000",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)


connect_args = {}

if DB_SSL:

    connect_args["ssl_context"] = (
        ssl.create_default_context()
    )


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args=connect_args
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass