from typing import Any

from django.db.models import QuerySet

from apps.core.exceptions import ServiceError
from apps.phones.models import Phone
from apps.phones.repositories import PhoneRepository, PhoneSearchCriteria
from apps.phones.serializers import PhoneSearchCriteriaSerializer


class PhoneService:
    def __init__(self) -> None:
        self.repo = PhoneRepository()

    def list_phones(self) -> QuerySet[Phone]:
        return self.repo.list_all()

    def get_phone(self, phone_id: int) -> Phone:
        phone = self.repo.get_by_id(phone_id)
        if not phone:
            raise ServiceError("Phone not found", code="not_found")
        return phone

    def search(self, params: dict[str, Any]) -> QuerySet[Phone]:
        serializer = PhoneSearchCriteriaSerializer(data=params)
        serializer.is_valid(raise_exception=True)
        criteria = PhoneSearchCriteria(**serializer.validated_data)
        return self.repo.search(criteria)

    def recommend(self, criteria_data: dict[str, Any]) -> QuerySet[Phone]:
        data = {**criteria_data}
        data.setdefault("limit", 5)
        criteria = PhoneSearchCriteria(**data)
        return self.repo.search(criteria)
