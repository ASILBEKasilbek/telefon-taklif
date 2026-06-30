from drf_spectacular.utils import extend_schema
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.chat.serializers import (
    ChatRequestSerializer,
    ChatResponseSerializer,
    ConversationDetailSerializer,
    ConversationSerializer,
    MessageSerializer,
)
from apps.chat.services import ChatService
from apps.core.responses import success_response


class ChatView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(request=ChatRequestSerializer, responses={200: ChatResponseSerializer})
    def post(self, request: Request) -> Response:
        serializer = ChatRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = ChatService()
        result = service.chat(
            user=request.user,
            message=serializer.validated_data["message"],
            conversation_id=serializer.validated_data.get("conversation_id"),
        )

        return success_response(data=result)


class ConversationListView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses={200: ConversationSerializer(many=True)})
    def get(self, request: Request) -> Response:
        service = ChatService()
        conversations = service.list_conversations(request.user)
        return success_response(data=ConversationSerializer(conversations, many=True).data)


class ConversationDetailView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses={200: ConversationDetailSerializer})
    def get(self, request: Request, pk: int) -> Response:
        service = ChatService()
        conversation = service.get_conversation(request.user, pk)
        return success_response(data=ConversationDetailSerializer(conversation).data)


class ConversationHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses={200: MessageSerializer(many=True)})
    def get(self, request: Request, pk: int) -> Response:
        service = ChatService()
        messages = service.get_conversation_history(request.user, pk)
        return success_response(data=MessageSerializer(messages, many=True).data)
