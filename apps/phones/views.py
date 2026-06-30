from drf_spectacular.utils import extend_schema
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.core.responses import success_response
from apps.phones.serializers import (
    PhoneListSerializer,
    PhoneSearchCriteriaSerializer,
    PhoneSerializer,
    RecommendationRequestSerializer,
)
from apps.phones.services import PhoneService


class PhoneListView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(responses={200: PhoneListSerializer(many=True)})
    def get(self, request: Request) -> Response:
        service = PhoneService()
        phones = service.list_phones()
        serializer = PhoneListSerializer(phones, many=True)
        return success_response(data=serializer.data)


class PhoneDetailView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(responses={200: PhoneSerializer})
    def get(self, request: Request, pk: int) -> Response:
        service = PhoneService()
        phone = service.get_phone(pk)
        return success_response(data=PhoneSerializer(phone).data)


class PhoneSearchView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        parameters=[PhoneSearchCriteriaSerializer],
        responses={200: PhoneListSerializer(many=True)},
    )
    def get(self, request: Request) -> Response:
        service = PhoneService()
        phones = service.search(request.query_params.dict())
        serializer = PhoneListSerializer(phones, many=True)
        return success_response(data=serializer.data)


class RecommendationView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        request=RecommendationRequestSerializer,
        responses={200: PhoneListSerializer(many=True)},
    )
    def post(self, request: Request) -> Response:
        serializer = RecommendationRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = PhoneService()
        phones = service.recommend(serializer.validated_data)
        return success_response(data=PhoneListSerializer(phones, many=True).data)
