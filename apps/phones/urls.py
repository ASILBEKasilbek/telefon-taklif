from django.urls import path

from apps.phones.views import (
    PhoneDetailView,
    PhoneListView,
    PhoneSearchView,
    RecommendationView,
)

urlpatterns = [
    path("", PhoneListView.as_view(), name="phone-list"),
    path("search/", PhoneSearchView.as_view(), name="phone-search"),
    path("recommend/", RecommendationView.as_view(), name="phone-recommend"),
    path("<int:pk>/", PhoneDetailView.as_view(), name="phone-detail"),
]
