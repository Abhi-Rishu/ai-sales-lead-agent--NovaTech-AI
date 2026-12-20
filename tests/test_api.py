import os
import unittest
import requests

from dotenv import load_dotenv

load_dotenv()


BASE_URL = os.getenv(
    "TEST_API_BASE_URL",
    "http://127.0.0.1:8000"
)


class TestSalesAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        api_key = os.getenv("NOVATECH_API_KEY")

        if not api_key:
            raise RuntimeError(
                "NOVATECH_API_KEY is not configured."
            )

        cls.session = requests.Session()

        cls.session.headers.update({
            "X-API-Key": api_key
        })

    @classmethod
    def tearDownClass(cls):

        cls.session.close()

    # SYSTEM HEALTH TEST

    def test_health_endpoint(self):

        response = requests.get(
            f"{BASE_URL}/health",
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["status"],
            "healthy"
        )

    # SECURITY TESTS

    def test_missing_api_key(self):

        response = requests.get(
            f"{BASE_URL}/api/leads",
            timeout=15
        )

        self.assertEqual(
            response.status_code,
            401
        )

    def test_invalid_api_key(self):

        response = requests.get(
            f"{BASE_URL}/api/leads",
            headers={
                "X-API-Key": "invalid-test-key"
            },
            timeout=15
        )

        self.assertEqual(
            response.status_code,
            401
        )

    # LEAD MANAGEMENT TESTS

    def test_get_all_leads(self):

        response = self.session.get(
            f"{BASE_URL}/api/leads",
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        self.assertIsInstance(
            response.json(),
            list
        )

    def test_filter_hot_leads(self):

        response = self.session.get(
            f"{BASE_URL}/api/leads",
            params={"category": "Hot"},
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        for lead in response.json():

            self.assertEqual(
                lead["category"],
                "Hot"
            )

    def test_invalid_category(self):

        response = self.session.get(
            f"{BASE_URL}/api/leads",
            params={"category": "Unknown"},
            timeout=15
        )

        self.assertEqual(response.status_code, 422)

    def test_nonexistent_lead(self):

        response = self.session.get(
            f"{BASE_URL}/api/leads/-1",
            timeout=15
        )

        self.assertEqual(response.status_code, 404)

    def test_invalid_lead_creation(self):

        response = self.session.post(
            f"{BASE_URL}/api/leads",
            json={
                "customer_name": "",
                "enquiry": ""
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)

    def test_invalid_status_update(self):

        response = self.session.patch(
            f"{BASE_URL}/api/leads/1/status",
            json={
                "status": "Invalid"
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)

    # AI ASSISTANT TEST

    def test_empty_chat_question(self):

        response = self.session.post(
            f"{BASE_URL}/api/chat",
            json={
                "question": ""
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)

    # RAG KNOWLEDGE TEST

    def test_invalid_knowledge_search(self):

        response = self.session.post(
            f"{BASE_URL}/api/knowledge/search",
            json={
                "query": "CRM",
                "top_k": 100
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)

    # ANALYTICS TEST

    def test_analytics(self):

        response = self.session.get(
            f"{BASE_URL}/api/analytics",
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(
            sum(
                data["category_distribution"].values()
            ),
            data["total_leads"]
        )

        self.assertEqual(
            sum(
                data["status_distribution"].values()
            ),
            data["total_leads"]
        )

        self.assertGreaterEqual(
            data["average_score"],
            0
        )

        self.assertLessEqual(
            data["average_score"],
            100
        )


if __name__ == "__main__":
    unittest.main()