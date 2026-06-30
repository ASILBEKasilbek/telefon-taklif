from typing import Any

from django.contrib.auth import get_user_model

from ai.agent import PhoneRecommendationAgent
from apps.chat.models import Conversation, Message
from apps.chat.repositories import ConversationRepository, MessageRepository
from apps.core.exceptions import ServiceError

User = get_user_model()


class ChatService:
    def __init__(self) -> None:
        self.conversation_repo = ConversationRepository()
        self.message_repo = MessageRepository()
        self.agent = PhoneRecommendationAgent()

    def list_conversations(self, user: User):
        return self.conversation_repo.get_user_conversations(user)

    def get_conversation(self, user: User, conversation_id: int) -> Conversation:
        conversation = self.conversation_repo.get_user_conversation(user, conversation_id)
        if not conversation:
            raise ServiceError("Conversation not found", code="not_found")
        return conversation

    def get_conversation_history(self, user: User, conversation_id: int) -> list[Message]:
        conversation = self.get_conversation(user, conversation_id)
        return list(self.message_repo.get_conversation_messages(conversation))

    def chat(
        self,
        user: User,
        message: str,
        conversation_id: int | None = None,
    ) -> dict[str, Any]:
        if conversation_id:
            conversation = self.get_conversation(user, conversation_id)
        else:
            conversation = self.conversation_repo.create(
                user=user,
                title=message[:80],
            )

        history = self.message_repo.get_history(conversation)
        self.message_repo.add_message(conversation, Message.Role.USER, message)

        result = self.agent.process_message(message, history)

        self.message_repo.add_message(
            conversation,
            Message.Role.ASSISTANT,
            result["message"],
            metadata={
                "type": result["type"],
                "intent": result.get("intent", {}),
                "phone_ids": [p["id"] for p in result.get("phones", [])],
            },
        )

        conversation.save(update_fields=["updated_at"])

        return {
            "conversation_id": conversation.id,
            "type": result["type"],
            "message": result["message"],
            "intent": result.get("intent", {}),
            "phones": result.get("phones", []),
        }
