
import unittest
import requests


BASE_URL = "http://127.0.0.1:8000"


class TestSalesAPI(unittest.TestCase):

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


    def test_get_all_leads(self):

        response = requests.get(
            f"{BASE_URL}/api/leads",
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        self.assertIsInstance(
            response.json(),
            list
        )


    def test_filter_hot_leads(self):

        response = requests.get(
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

        response = requests.get(
            f"{BASE_URL}/api/leads",
            params={"category": "Unknown"},
            timeout=15
        )

        self.assertEqual(response.status_code, 422)


    def test_nonexistent_lead(self):

        response = requests.get(
            f"{BASE_URL}/api/leads/-1",
            timeout=15
        )

        self.assertEqual(response.status_code, 404)


    def test_invalid_lead_creation(self):

        response = requests.post(
            f"{BASE_URL}/api/leads",
            json={
                "customer_name": "",
                "enquiry": ""
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)


    def test_invalid_status_update(self):

        response = requests.patch(
            f"{BASE_URL}/api/leads/1/status",
            json={"status": "Invalid"},
            timeout=15
        )

        self.assertEqual(response.status_code, 422)


    def test_empty_chat_question(self):

        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={"question": ""},
            timeout=15
        )

        self.assertEqual(response.status_code, 422)


    def test_invalid_knowledge_search(self):

        response = requests.post(
            f"{BASE_URL}/api/knowledge/search",
            json={
                "query": "CRM",
                "top_k": 100
            },
            timeout=15
        )

        self.assertEqual(response.status_code, 422)


    def test_analytics(self):

        response = requests.get(
            f"{BASE_URL}/api/analytics",
            timeout=15
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(
            sum(data["category_distribution"].values()),
            data["total_leads"]
        )

        self.assertEqual(
            sum(data["status_distribution"].values()),
            data["total_leads"]
        )

        self.assertGreaterEqual(
            data["average_score"], 0
        )

        self.assertLessEqual(
            data["average_score"], 100
        )


if __name__ == "__main__":
    unittest.main()
