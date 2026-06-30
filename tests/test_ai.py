import pytest
from decimal import Decimal

from ai.intent_parser import IntentParser
from apps.phones.repositories import PhoneRepository, PhoneSearchCriteria


@pytest.mark.django_db
class TestIntentParser:
    def test_rule_based_price_extraction(self):
        parser = IntentParser()
        intent = parser._rule_based_parse("Menga 6 million so'mgacha telefon kerak")
        assert intent.price_max == Decimal("6000000")

    def test_rule_based_gaming(self):
        parser = IntentParser()
        intent = parser._rule_based_parse("PUBG uchun kuchli telefon kerak")
        assert intent.gaming is True
        assert intent.ram_min == 8

    def test_rule_based_brand(self):
        parser = IntentParser()
        intent = parser._rule_based_parse("iPhone yoki Samsung tavsiya qil")
        assert "Apple" in intent.brands or "Samsung" in intent.brands


@pytest.mark.django_db
class TestPhoneRepository:
    def test_search_by_price_and_camera(self, sample_phone):
        repo = PhoneRepository()
        criteria = PhoneSearchCriteria(price_max=Decimal("5000000"), camera=True, limit=10)
        results = repo.search(criteria)
        assert results.count() >= 1
