from rest_framework import serializers

from apps.chat.models import Conversation, Message
from apps.phones.serializers import PhoneListSerializer


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ("id", "role", "content", "metadata", "created_at")


class ConversationSerializer(serializers.ModelSerializer):
    message_count = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ("id", "title", "is_active", "message_count", "created_at", "updated_at")

    def get_message_count(self, obj: Conversation) -> int:
        return obj.messages.count()


class ConversationDetailSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = ("id", "title", "is_active", "messages", "created_at", "updated_at")


class ChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(min_length=1, max_length=2000)
    conversation_id = serializers.IntegerField(required=False, allow_null=True)


class ChatResponseSerializer(serializers.Serializer):
    conversation_id = serializers.IntegerField()
    type = serializers.CharField()
    message = serializers.CharField()
    intent = serializers.DictField()
    phones = PhoneListSerializer(many=True)
