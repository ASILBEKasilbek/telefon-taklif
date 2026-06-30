import pytest
from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from apps.phones.models import Phone

User = get_user_model()


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="testpass123",
    )


@pytest.fixture
def auth_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def sample_phone(db):
    return Phone.objects.create(
        brand="Samsung",
        model="Galaxy A55",
        price=Decimal("4500000"),
        ram=8,
        storage=256,
        processor="Exynos 1480",
        battery=5000,
        screen_size=Decimal("6.6"),
        display_type="AMOLED",
        main_camera="50MP",
        operating_system="Android 14",
        supports_5g=True,
    )
