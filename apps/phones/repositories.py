from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional

from django.db.models import Q, QuerySet

from apps.core.repository import BaseRepository
from apps.phones.models import Phone


@dataclass
class PhoneSearchCriteria:
    price_min: Optional[Decimal] = None
    price_max: Optional[Decimal] = None
    brand: Optional[str] = None
    brands: list[str] = field(default_factory=list)
    ram_min: Optional[int] = None
    storage_min: Optional[int] = None
    camera: bool = False
    gaming: bool = False
    supports_5g: Optional[bool] = None
    nfc: Optional[bool] = None
    query: Optional[str] = None
    limit: int = 10


class PhoneRepository(BaseRepository[Phone]):
    model = Phone

    def get_queryset(self) -> QuerySet[Phone]:
        return super().get_queryset().filter(is_active=True)

    def search(self, criteria: PhoneSearchCriteria) -> QuerySet[Phone]:
        qs = self.get_queryset()

        if criteria.price_min is not None:
            qs = qs.filter(price__gte=criteria.price_min)
        if criteria.price_max is not None:
            qs = qs.filter(price__lte=criteria.price_max)

        if criteria.brand:
            qs = qs.filter(brand__iexact=criteria.brand)
        elif criteria.brands:
            brand_filter = Q()
            for brand in criteria.brands:
                brand_filter |= Q(brand__iexact=brand)
            qs = qs.filter(brand_filter)

        if criteria.ram_min is not None:
            qs = qs.filter(ram__gte=criteria.ram_min)
        if criteria.storage_min is not None:
            qs = qs.filter(storage__gte=criteria.storage_min)
        if criteria.supports_5g is not None:
            qs = qs.filter(supports_5g=criteria.supports_5g)
        if criteria.nfc is not None:
            qs = qs.filter(nfc=criteria.nfc)

        if criteria.gaming:
            qs = qs.filter(ram__gte=8).order_by("-ram", "-refresh_rate", "price")
        elif criteria.camera:
            qs = qs.order_by("-main_camera", "price")

        if criteria.query:
            qs = qs.filter(
                Q(brand__icontains=criteria.query)
                | Q(model__icontains=criteria.query)
                | Q(processor__icontains=criteria.query)
                | Q(description__icontains=criteria.query)
            )

        return qs[: criteria.limit]

    def get_by_brand_model(self, brand: str, model: str) -> Optional[Phone]:
        try:
            return self.get_queryset().get(brand__iexact=brand, model__iexact=model)
        except Phone.DoesNotExist:
            return None
