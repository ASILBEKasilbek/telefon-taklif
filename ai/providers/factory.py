import logging

from django.conf import settings

from ai.providers.base import BaseLLMProvider
from ai.providers.gemini_provider import GeminiProvider
from ai.providers.local_provider import LocalLLMProvider
from ai.providers.openai_provider import OpenAIProvider

logger = logging.getLogger(__name__)


def get_llm_provider() -> BaseLLMProvider:
    provider = settings.LLM_PROVIDER.lower()

    if provider == "openai" and settings.OPENAI_API_KEY:
        return OpenAIProvider()

    if provider == "gemini" and settings.GEMINI_API_KEY:
        return GeminiProvider()

    if provider == "local":
        return LocalLLMProvider()

    if settings.OPENAI_API_KEY:
        logger.warning("Falling back to OpenAI provider")
        return OpenAIProvider()

    if settings.GEMINI_API_KEY:
        logger.warning("Falling back to Gemini provider")
        return GeminiProvider()

    logger.warning("No API key configured, using local LLM")
    return LocalLLMProvider()
