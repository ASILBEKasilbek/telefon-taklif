from django.urls import path

from apps.chat.views import (
    ChatView,
    ConversationDetailView,
    ConversationHistoryView,
    ConversationListView,
)

urlpatterns = [
    path("", ChatView.as_view(), name="chat"),
    path("conversations/", ConversationListView.as_view(), name="conversation-list"),
    path("conversations/<int:pk>/", ConversationDetailView.as_view(), name="conversation-detail"),
    path(
        "conversations/<int:pk>/history/",
        ConversationHistoryView.as_view(),
        name="conversation-history",
    ),
]
