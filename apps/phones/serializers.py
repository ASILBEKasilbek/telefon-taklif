from decimal import Decimal

from rest_framework import serializers

from apps.phones.models import Phone


class PhoneSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = Phone
        fields = (
            "id",
            "brand",
            "model",
            "full_name",
            "price",
            "ram",
            "storage",
            "processor",
            "gpu",
            "battery",
            "charging_speed",
            "screen_size",
            "display_type",
            "refresh_rate",
            "main_camera",
            "front_camera",
            "operating_system",
            "release_date",
            "supports_5g",
            "nfc",
            "water_resistance",
            "description",
            "images",
            "created_at",
            "updated_at",
        )


class PhoneListSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = Phone
        fields = (
            "id",
            "brand",
            "model",
            "full_name",
            "price",
            "ram",
            "storage",
            "main_camera",
            "operating_system",
            "supports_5g",
            "images",
        )


class PhoneSearchCriteriaSerializer(serializers.Serializer):
    price_min = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    price_max = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    brand = serializers.CharField(required=False, allow_blank=True)
    brands = serializers.ListField(child=serializers.CharField(), required=False)
    ram_min = serializers.IntegerField(required=False, min_value=1)
    storage_min = serializers.IntegerField(required=False, min_value=1)
    camera = serializers.BooleanField(default=False)
    gaming = serializers.BooleanField(default=False)
    supports_5g = serializers.BooleanField(required=False, allow_null=True)
    nfc = serializers.BooleanField(required=False, allow_null=True)
    query = serializers.CharField(required=False, allow_blank=True)
    limit = serializers.IntegerField(default=20, min_value=1, max_value=50)


class RecommendationRequestSerializer(serializers.Serializer):
    price_min = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False, allow_null=True
    )
    price_max = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False, allow_null=True
    )
    brand = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    brands = serializers.ListField(child=serializers.CharField(), required=False)
    ram_min = serializers.IntegerField(required=False, allow_null=True)
    storage_min = serializers.IntegerField(required=False, allow_null=True)
    camera = serializers.BooleanField(default=False)
    gaming = serializers.BooleanField(default=False)
    supports_5g = serializers.BooleanField(required=False, allow_null=True)
    nfc = serializers.BooleanField(required=False, allow_null=True)
    limit = serializers.IntegerField(default=5, min_value=1, max_value=10)
