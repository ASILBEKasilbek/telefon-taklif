import json
import logging
from typing import Any

import google.generativeai as genai
from django.conf import settings

from ai.providers.base import BaseLLMProvider

logger = logging.getLogger(__name__)


class GeminiProvider(BaseLLMProvider):
    def __init__(self) -> None:
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)

    def complete(self, system_prompt: str, user_prompt: str, **kwargs: Any) -> str:
        prompt = f"{system_prompt}\n\nUser: {user_prompt}"
        response = self.model.generate_content(prompt)
        return response.text or ""

    def complete_json(self, system_prompt: str, user_prompt: str, **kwargs: Any) -> dict[str, Any]:
        prompt = (
            f"{system_prompt}\n\n"
            "Respond ONLY with valid JSON. No markdown, no explanation.\n\n"
            f"User: {user_prompt}"
        )
        response = self.model.generate_content(prompt)
        text = (response.text or "{}").strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
