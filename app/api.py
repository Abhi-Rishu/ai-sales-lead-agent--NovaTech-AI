import time

from fastapi import Request

from fastapi.responses import JSONResponse

from app.logger import logger

from fastapi import FastAPI, HTTPException

from sqlalchemy import text

from app.database import engine

from app.config import GEMINI_MODEL

from fastapi import Depends
from app.security import require_api_key

from app.routes import (
    leads,
    chat,
    analytics,
    knowledge
)


app = FastAPI(
    title="AI-Powered Sales & Lead Management Agent",
    description=(
        "Agentic AI application built using "
        "LangChain, LangGraph, Gemini, FastAPI, "
        "PostgreSQL and RAG."
    ),
    version="1.0.0"
)


# Register API routers

protected_dependencies = [
    Depends(require_api_key)
]

app.include_router(
    leads.router,
    dependencies=protected_dependencies
)

app.include_router(
    chat.router,
    dependencies=protected_dependencies
)

app.include_router(
    analytics.router,
    dependencies=protected_dependencies
)

app.include_router(
    knowledge.router,
    dependencies=protected_dependencies
)


# Application information

@app.get("/", tags=["System"])
def root():

    return {
        "application": "AI Sales Lead Management Agent",
        "version": "1.0.0",
        "model": GEMINI_MODEL,
        "framework": "LangChain + LangGraph",
        "database": "PostgreSQL",
        "documentation": "/docs"
    }


# Database health check

@app.get("/health", tags=["System"])
def health_check():

    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1")
            )

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Database unavailable."
        )


@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.perf_counter()

    try:

        response = await call_next(request)

    except Exception:

        logger.exception(
            "Unhandled application error"
        )

        return JSONResponse(
            status_code=500,
            content={
                "detail": "An internal server error occurred."
            }
        )

    duration = round(
        time.perf_counter() - start_time,
        4
    )

    logger.info(
        "%s %s | Status: %s | Duration: %ss",
        request.method,
        request.url.path,
        response.status_code,
        duration
    )

    return response

