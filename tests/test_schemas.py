
import unittest

from pydantic import ValidationError

from app.api_schemas import (
    LeadCreateRequest,
    LeadStatusUpdate,
    ChatRequest,
    KnowledgeSearchRequest
)


class TestAPISchemas(unittest.TestCase):

    def test_valid_customer(self):

        request = LeadCreateRequest(
            customer_name="Test Customer",
            customer_email="test@example.com",
            enquiry="We require CRM software."
        )

        self.assertEqual(
            request.customer_name,
            "Test Customer"
        )


    def test_empty_customer_name(self):

        with self.assertRaises(ValidationError):

            LeadCreateRequest(
                customer_name="",
                enquiry="We require CRM software."
            )


    def test_short_enquiry(self):

        with self.assertRaises(ValidationError):

            LeadCreateRequest(
                customer_name="Test Customer",
                enquiry="Hi"
            )


    def test_optional_email(self):

        request = LeadCreateRequest(
            customer_name="Test Customer",
            enquiry="We require accounting software."
        )

        self.assertIsNone(request.customer_email)


    def test_valid_lead_status(self):

        request = LeadStatusUpdate(
            status="Contacted"
        )

        self.assertEqual(
            request.status,
            "Contacted"
        )


    def test_invalid_lead_status(self):

        with self.assertRaises(ValidationError):

            LeadStatusUpdate(
                status="Invalid"
            )


    def test_empty_chat_question(self):

        with self.assertRaises(ValidationError):

            ChatRequest(question="   ")


    def test_invalid_top_k(self):

        with self.assertRaises(ValidationError):

            KnowledgeSearchRequest(
                query="CRM pricing",
                top_k=100
            )


    def test_valid_knowledge_query(self):

        request = KnowledgeSearchRequest(
            query="CRM pricing",
            top_k=3
        )

        self.assertEqual(request.top_k, 3)


if __name__ == "__main__":
    unittest.main()
