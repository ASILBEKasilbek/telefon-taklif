import json
import logging
import re
from decimal import Decimal
from pathlib import Path
from typing import Any

from ai.providers.factory import get_llm_provider
from ai.schemas import ExtractedIntent

logger = logging.getLogger(__name__)

PROMPTS_DIR = Path(__file__).parent / "prompts"


def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


class IntentParser:
    def __init__(self) -> None:
        self.llm = get_llm_provider()
        self.system_prompt = load_prompt("intent_extraction.txt")

    def parse(self, message: str, history: list[dict[str, str]] | None = None) -> ExtractedIntent:
        context = self._build_context(message, history or [])

        try:
            result = self.llm.complete_json(self.system_prompt, context)
            return ExtractedIntent.from_dict(result)
        except (json.JSONDecodeError, ValueError, KeyError) as exc:
            logger.warning("LLM intent parsing failed, using rule-based fallback: %s", exc)
            return self._rule_based_parse(message)

    def _build_context(self, message: str, history: list[dict[str, str]]) -> str:
        lines = []
        for item in history[-6:]:
            role = item.get("role", "user")
            content = item.get("content", "")
            lines.append(f"{role}: {content}")
        lines.append(f"user: {message}")
        return "\n".join(lines)

    def _rule_based_parse(self, message: str) -> ExtractedIntent:
        text = message.lower()
        intent = ExtractedIntent()

        price_match = re.search(
            r"(\d+(?:[.,]\d+)?)\s*(million|mln|ming|so'm|som|sum)",
            text,
        )
        if price_match:
            amount = float(price_match.group(1).replace(",", "."))
            unit = price_match.group(2)
            if unit in ("million", "mln"):
                intent.price_max = Decimal(str(int(amount * 1_000_000)))
            elif unit == "ming":
                intent.price_max = Decimal(str(int(amount * 1_000)))

        brands = ["iphone", "apple", "samsung", "xiaomi", "redmi", "huawei", "oppo", "vivo", "realme"]
        found_brands = []
        for brand in brands:
            if brand in text:
                mapped = "Apple" if brand in ("iphone", "apple") else brand.capitalize()
                if brand == "redmi":
                    mapped = "Xiaomi"
                found_brands.append(mapped)

        if found_brands:
            intent.brands = list(dict.fromkeys(found_brands))
            if len(intent.brands) == 1:
                intent.brand = intent.brands[0]

        if any(word in text for word in ("kamera", "camera", "selfie", "video")):
            intent.camera = True

        if any(word in text for word in ("pubg", "game", "gaming", "o'yin", "oyin", "genshin")):
            intent.gaming = True
            intent.ram_min = 8

        if "5g" in text:
            intent.supports_5g = True

        if not intent.price_max and not intent.camera and not intent.gaming and not intent.brands:
            intent.needs_clarification = True
            intent.clarification_question = "Byudjetingiz qancha va telefonni nima uchun ishlatmoqchisiz?"

        return intent
