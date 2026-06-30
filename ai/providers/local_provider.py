import json
import logging
from typing import Any

import httpx
from django.conf import settings

from ai.providers.base import BaseLLMProvider

logger = logging.getLogger(__name__)


class LocalLLMProvider(BaseLLMProvider):
    def __init__(self) -> None:
        self.base_url = settings.LOCAL_LLM_URL.rstrip("/")
        self.model = settings.LOCAL_LLM_MODEL

    def complete(self, system_prompt: str, user_prompt: str, **kwargs: Any) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
        }
        with httpx.Client(timeout=120.0) as client:
            response = client.post(f"{self.base_url}/api/chat", json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "")

    def complete_json(self, system_prompt: str, user_prompt: str, **kwargs: Any) -> dict[str, Any]:
        system_prompt = (
            f"{system_prompt}\nRespond ONLY with valid JSON. No markdown, no explanation."
        )
        content = self.complete(system_prompt, user_prompt, **kwargs)
        text = content.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
