import pytest


@pytest.mark.django_db
class TestChatAPI:
    def test_chat_requires_auth(self, api_client):
        response = api_client.post(
            "/api/v1/chat/",
            {"message": "Menga telefon kerak"},
            format="json",
        )
        assert response.status_code == 401

    def test_chat_creates_conversation(self, auth_client, sample_phone, mocker):
        mocker.patch(
            "ai.agent.PhoneRecommendationAgent.process_message",
            return_value={
                "type": "recommendation",
                "message": "Samsung Galaxy A55 tavsiya qilaman.",
                "intent": {"price_max": 6000000},
                "phones": [{"id": sample_phone.id, "brand": "Samsung", "model": "Galaxy A55"}],
            },
        )

        response = auth_client.post(
            "/api/v1/chat/",
            {"message": "6 milliongacha telefon kerak"},
            format="json",
        )
        assert response.status_code == 200
        assert response.data["success"] is True
        assert "conversation_id" in response.data["data"]

    def test_conversation_list(self, auth_client):
        response = auth_client.get("/api/v1/chat/conversations/")
        assert response.status_code == 200
