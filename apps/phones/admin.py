from django.contrib import admin

from apps.phones.models import Phone


@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = (
        "brand",
        "model",
        "price",
        "ram",
        "storage",
        "supports_5g",
        "is_active",
    )
    list_filter = ("brand", "supports_5g", "nfc", "is_active")
    search_fields = ("brand", "model", "processor", "description")
    readonly_fields = ("created_at", "updated_at")
