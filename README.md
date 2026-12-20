
# AI-Powered Sales & Lead Management Agent

An end-to-end Agentic AI application designed to automate
customer lead qualification, sales prioritization,
product knowledge retrieval, and personalized follow-up
generation.

## Project Overview

The application uses Gemini LLM, LangChain and LangGraph
to analyze customer enquiries, classify leads, retrieve
company knowledge, and generate grounded sales responses.

It provides a FastAPI REST backend, PostgreSQL database,
and an interactive Streamlit frontend.

## Live Deployment

- [Live Application](https://novatech-ai-frontend.onrender.com)
- [FastAPI Documentation](https://novatech-ai-backend.onrender.com/docs)

The application is containerized using Docker and deployed
on Render Cloud with Neon PostgreSQL.

Features include API key authentication, password-protected
dashboard access, rate limiting, and 32 automated tests.

Note: Free-tier cloud services may experience cold starts.
Demo access credentials are available upon request.

## Key Features

- AI-powered customer lead qualification
- Structured output using Pydantic
- Lead scoring on a scale of 0 to 100
- Hot, Warm and Cold lead classification
- LangGraph conditional workflow orchestration
- Dynamic LLM tool calling
- Sequential multi-tool execution
- Retrieval-Augmented Generation (RAG)
- Gemini text embeddings with 768 dimensions
- NumPy-based cosine similarity search
- PostgreSQL JSONB embedding storage
- AI-generated customer follow-up drafts
- Interactive sales analytics dashboard
- Customer lead management and status updates
- CSV export
- REST API with Swagger documentation
- Application logging and exception handling
- 25 automated unit and integration tests

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| LLM Framework | LangChain |
| Agent Orchestration | LangGraph |
| Structured Output | Pydantic |
| Embedding Model | Gemini Embedding 001 |
| Semantic Search | NumPy Cosine Similarity |
| Database | PostgreSQL |
| Vector Storage | PostgreSQL JSONB |
| ORM | SQLAlchemy |
| Database Driver | pg8000 |
| Backend | FastAPI |
| ASGI Server | Uvicorn |
| Frontend | Streamlit |
| Testing | unittest |
| Version Control | Git |

## System Architecture

```mermaid
flowchart TD
    A[Streamlit Frontend] --> B[FastAPI REST API]
    B --> C[Lead Qualification Agent]
    B --> D[Conversational AI Assistant]
    C --> E[Gemini Structured Output]
    E --> F[Conditional Lead Routing]
    F --> G[Knowledge Retrieval]
    G --> H[Follow-up Generation]
    H --> I[(PostgreSQL)]
    D --> J[Dynamic Tool Calling]
    J --> I
    J --> G
    G --> K[Gemini Embeddings]
    G --> L[NumPy Cosine Similarity]
    L --> I
```

## Lead Scoring Criteria

| Factor | Maximum Score |
|---|---:|
| Purchase Intent | 30 |
| Customer Requirement | 25 |
| Budget | 25 |
| Timeline | 20 |
| Total | 100 |

### Lead Classification

- Hot: 80-100
- Warm: 40-79
- Cold: 0-39

## Agentic AI Workflow

1. Receive customer enquiry.
2. Analyze the enquiry using Gemini.
3. Generate structured lead analysis.
4. Calculate the final lead score.
5. Classify the lead.
6. Route the lead through LangGraph.
7. Retrieve relevant company knowledge.
8. Generate a grounded follow-up draft.
9. Save the lead in PostgreSQL.

## Agentic RAG

The conversational assistant dynamically selects
database and knowledge retrieval tools.

For example:

"Find lead ID 1 and tell me the pricing of the
software he requires."

The assistant retrieves customer information,
identifies the product requirement, searches the
knowledge base and generates a grounded answer
with source references.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Database health check |
| POST | /api/leads | Create and analyze lead |
| GET | /api/leads | Retrieve leads |
| GET | /api/leads/{id} | Retrieve specific lead |
| PATCH | /api/leads/{id}/status | Update status |
| GET | /api/analytics | Sales analytics |
| POST | /api/chat | Conversational AI |
| POST | /api/knowledge/search | Semantic search |

## Local Installation

### Prerequisites

- Python 3.14
- PostgreSQL
- Git
- Gemini API key

### Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure environment variables

Copy `.env.example` to `.env` and configure the
Gemini API key and PostgreSQL credentials.

Create a PostgreSQL database matching DB_NAME
in the environment configuration.

Never commit actual credentials to version control.

### Initialize the database

```bash
python -m app.init_db
```

### Ingest the knowledge base

```bash
python -m app.ingest_knowledge
```

### Start the backend

```bash
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000
```

### Start the frontend

Run in a separate terminal:

```bash
python -m streamlit run frontend/dashboard.py
```

Dashboard: http://localhost:8501

Swagger UI: http://localhost:8000/docs

## Command-Line Application

```bash
python -m app.main
```

## Automated Testing

Keep the FastAPI backend running and execute:

```bash
python -m unittest discover -s tests -v
```

### Test Results

- Cosine similarity tests: 6 passed
- Pydantic validation tests: 9 passed
- REST API integration tests: 10 passed
- Total: 25 passed

## Evaluation

Semantic retrieval returned the expected document
as the top-ranked result for four demonstration
queries covering CRM pricing, inventory features,
discount policies and accounting software.

These results represent a small demonstration
evaluation rather than a comprehensive benchmark.

## Security and Reliability

- Environment-based credential management
- Input validation using Pydantic
- Read-only LLM database tools
- Centralized HTTP exception handling
- Rotating application logs
- HTML escaping for customer data
- CSV formula injection mitigation

## Current Limitations

- Exact vector search rather than an ANN index
- No production authentication or authorization
- No persistent API chat sessions
- Limited retrieval evaluation dataset
- Docker deployment has not been verified
- Designed for local demonstration purposes

## Future Enhancements

- FAISS or pgvector integration
- Persistent conversation memory
- Role-based access control
- Automated RAG evaluation
- Verified Docker deployment
- Cloud deployment and CI/CD

## Disclaimer

NovaTech Solutions, customer records, product details
and pricing are fictional demonstration data.

AI-generated follow-up messages are drafts and
require human review before sending.

## Author

Abhinav Prakash Verma

Agentic AI | Generative AI | Python | Backend Development
