from decimal import Decimal

import pytest
from django.urls import reverse

from apps.phones.models import Phone


@pytest.mark.django_db
class TestPhoneAPI:
    def test_phone_list(self, api_client, sample_phone):
        response = api_client.get("/api/v1/phones/")
        assert response.status_code == 200
        assert response.data["success"] is True
        assert len(response.data["data"]) >= 1

    def test_phone_detail(self, api_client, sample_phone):
        response = api_client.get(f"/api/v1/phones/{sample_phone.id}/")
        assert response.status_code == 200
        assert response.data["data"]["brand"] == "Samsung"

    def test_phone_search_by_price(self, api_client, sample_phone):
        response = api_client.get("/api/v1/phones/search/", {"price_max": "5000000"})
        assert response.status_code == 200
        assert len(response.data["data"]) >= 1

    def test_recommendation_requires_auth(self, api_client):
        response = api_client.post(
            "/api/v1/phones/recommend/",
            {"price_max": "6000000", "camera": True},
            format="json",
        )
        assert response.status_code == 401

    def test_recommendation_authenticated(self, auth_client, sample_phone):
        response = auth_client.post(
            "/api/v1/phones/recommend/",
            {"price_max": "6000000", "camera": True},
            format="json",
        )
        assert response.status_code == 200
        assert response.data["success"] is True
