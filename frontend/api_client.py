
import requests


BASE_URL = "http://127.0.0.1:8000"


def api_request(method, endpoint, **kwargs):

    response = requests.request(
        method=method,
        url=f"{BASE_URL}{endpoint}",
        timeout=120,
        **kwargs
    )

    response.raise_for_status()

    return response.json()


def check_health():

    return api_request(
        "GET",
        "/health"
    )


def get_analytics():

    return api_request(
        "GET",
        "/api/analytics"
    )


def get_leads(category=None):

    params = {}

    if category and category != "All":
        params["category"] = category

    return api_request(
        "GET",
        "/api/leads",
        params=params
    )


def get_lead(lead_id):

    return api_request(
        "GET",
        f"/api/leads/{lead_id}"
    )


def create_lead(name, email, enquiry):

    return api_request(
        "POST",
        "/api/leads",
        json={
            "customer_name": name,
            "customer_email": email or None,
            "enquiry": enquiry
        }
    )


def update_status(lead_id, status):

    return api_request(
        "PATCH",
        f"/api/leads/{lead_id}/status",
        json={
            "status": status
        }
    )


def chat(question):

    return api_request(
        "POST",
        "/api/chat",
        json={
            "question": question
        }
    )


def search_knowledge(query, top_k=3):

    return api_request(
        "POST",
        "/api/knowledge/search",
        json={
            "query": query,
            "top_k": top_k
        }
    )
