import json
import logging
from typing import Any

from django.db.models import QuerySet

from ai.intent_parser import IntentParser, load_prompt
from ai.providers.factory import get_llm_provider
from ai.schemas import ExtractedIntent
from apps.phones.models import Phone
from apps.phones.repositories import PhoneRepository, PhoneSearchCriteria

logger = logging.getLogger(__name__)


class PhoneRecommendationAgent:
    def __init__(self) -> None:
        self.intent_parser = IntentParser()
        self.llm = get_llm_provider()
        self.phone_repo = PhoneRepository()
        self.recommendation_prompt = load_prompt("recommendation_response.txt")
        self.follow_up_prompt = load_prompt("follow_up.txt")

    def process_message(
        self,
        message: str,
        history: list[dict[str, str]] | None = None,
    ) -> dict[str, Any]:
        history = history or []
        intent = self.intent_parser.parse(message, history)

        if intent.needs_clarification:
            question = intent.clarification_question or self._generate_follow_up(message, history)
            return {
                "type": "follow_up",
                "message": question,
                "intent": intent.to_criteria(),
                "phones": [],
            }

        phones = self._query_phones(intent)

        if not phones.exists():
            return {
                "type": "no_results",
                "message": (
                    "Afsus, berilgan mezonlar bo'yicha telefon topilmadi. "
                    "Byudjet yoki talablarni biroz o'zgartirishni xohlaysizmi?"
                ),
                "intent": intent.to_criteria(),
                "phones": [],
            }

        response_text = self._generate_recommendation(message, phones, intent)

        return {
            "type": "recommendation",
            "message": response_text,
            "intent": intent.to_criteria(),
            "phones": self._serialize_phones(phones),
        }

    def _query_phones(self, intent: ExtractedIntent) -> QuerySet[Phone]:
        criteria = PhoneSearchCriteria(**intent.to_criteria(), limit=5)
        return self.phone_repo.search(criteria)

    def _generate_recommendation(
        self,
        user_message: str,
        phones: QuerySet[Phone],
        intent: ExtractedIntent,
    ) -> str:
        phone_data = self._serialize_phones(phones)
        user_prompt = (
            f"Foydalanuvchi: {user_message}\n\n"
            f"Qidiruv mezonlari: {json.dumps(intent.to_criteria(), ensure_ascii=False, default=str)}\n\n"
            f"Topilgan telefonlar: {json.dumps(phone_data, ensure_ascii=False)}"
        )

        try:
            return self.llm.complete(self.recommendation_prompt, user_prompt)
        except Exception as exc:
            logger.error("Recommendation generation failed: %s", exc)
            return self._fallback_recommendation(phones)

    def _generate_follow_up(self, message: str, history: list[dict[str, str]]) -> str:
        context = "\n".join(
            f"{item['role']}: {item['content']}" for item in history[-4:]
        )
        user_prompt = f"{context}\nuser: {message}"

        try:
            return self.llm.complete(self.follow_up_prompt, user_prompt)
        except Exception as exc:
            logger.error("Follow-up generation failed: %s", exc)
            return "Byudjetingiz qancha va telefonni asosan nima uchun ishlatmoqchisiz?"

    def _fallback_recommendation(self, phones: QuerySet[Phone]) -> str:
        lines = ["Sizga quyidagi telefonlarni tavsiya qilaman:\n"]
        for phone in phones:
            lines.append(
                f"- {phone.full_name}: {phone.price:,.0f} so'm, "
                f"{phone.ram}GB RAM, {phone.main_camera} kamera"
            )
        return "\n".join(lines)

    def _serialize_phones(self, phones: QuerySet[Phone]) -> list[dict[str, Any]]:
        return [
            {
                "id": phone.id,
                "brand": phone.brand,
                "model": phone.model,
                "price": float(phone.price),
                "ram": phone.ram,
                "storage": phone.storage,
                "main_camera": phone.main_camera,
                "battery": phone.battery,
                "processor": phone.processor,
                "supports_5g": phone.supports_5g,
            }
            for phone in phones
        ]
