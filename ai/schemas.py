from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, Optional


@dataclass
class ExtractedIntent:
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
    needs_clarification: bool = False
    clarification_question: Optional[str] = None
    raw_intent: str = "recommendation"

    def to_criteria(self) -> dict[str, Any]:
        return {
            "price_min": self.price_min,
            "price_max": self.price_max,
            "brand": self.brand,
            "brands": self.brands,
            "ram_min": self.ram_min,
            "storage_min": self.storage_min,
            "camera": self.camera,
            "gaming": self.gaming,
            "supports_5g": self.supports_5g,
            "nfc": self.nfc,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ExtractedIntent":
        brands = data.get("brands") or []
        if data.get("brand") and not brands:
            brands = [data["brand"]]

        return cls(
            price_min=data.get("price_min"),
            price_max=data.get("price_max"),
            brand=data.get("brand"),
            brands=brands,
            ram_min=data.get("ram_min"),
            storage_min=data.get("storage_min"),
            camera=bool(data.get("camera", False)),
            gaming=bool(data.get("gaming", False)),
            supports_5g=data.get("supports_5g"),
            nfc=data.get("nfc"),
            needs_clarification=bool(data.get("needs_clarification", False)),
            clarification_question=data.get("clarification_question"),
            raw_intent=data.get("intent", "recommendation"),
        )
