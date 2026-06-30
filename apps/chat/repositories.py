from typing import Optional

from django.contrib.auth import get_user_model
from django.db.models import QuerySet

from apps.chat.models import Conversation, Message
from apps.core.repository import BaseRepository

User = get_user_model()


class ConversationRepository(BaseRepository[Conversation]):
    model = Conversation

    def get_user_conversations(self, user: User) -> QuerySet[Conversation]:
        return self.get_queryset().filter(user=user, is_active=True)

    def get_user_conversation(self, user: User, conversation_id: int) -> Optional[Conversation]:
        try:
            return self.get_queryset().get(user=user, pk=conversation_id)
        except Conversation.DoesNotExist:
            return None


class MessageRepository(BaseRepository[Message]):
    model = Message

    def get_conversation_messages(self, conversation: Conversation) -> QuerySet[Message]:
        return self.get_queryset().filter(conversation=conversation)

    def add_message(
        self,
        conversation: Conversation,
        role: str,
        content: str,
        metadata: dict | None = None,
    ) -> Message:
        return self.create(
            conversation=conversation,
            role=role,
            content=content,
            metadata=metadata or {},
        )

    def get_history(self, conversation: Conversation, limit: int = 20) -> list[dict[str, str]]:
        messages = self.get_conversation_messages(conversation).order_by("-created_at")[:limit]
        history = [{"role": msg.role, "content": msg.content} for msg in reversed(list(messages))]
        return history
