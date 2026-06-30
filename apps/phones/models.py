from django.db import models


class Phone(models.Model):
    brand = models.CharField(max_length=100, db_index=True)
    model = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=12, decimal_places=2, db_index=True)
    ram = models.PositiveIntegerField(help_text="RAM in GB")
    storage = models.PositiveIntegerField(help_text="Storage in GB")
    processor = models.CharField(max_length=200)
    gpu = models.CharField(max_length=200, blank=True)
    battery = models.PositiveIntegerField(help_text="Battery capacity in mAh")
    charging_speed = models.PositiveIntegerField(help_text="Charging speed in W", default=0)
    screen_size = models.DecimalField(max_digits=4, decimal_places=2, help_text="Inches")
    display_type = models.CharField(max_length=100)
    refresh_rate = models.PositiveIntegerField(help_text="Hz", default=60)
    main_camera = models.CharField(max_length=200)
    front_camera = models.CharField(max_length=100, blank=True)
    operating_system = models.CharField(max_length=100)
    release_date = models.DateField(null=True, blank=True)
    supports_5g = models.BooleanField(default=False)
    nfc = models.BooleanField(default=False)
    water_resistance = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    images = models.JSONField(default=list, blank=True)
    embedding = models.JSONField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "phones"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["brand", "price"]),
            models.Index(fields=["ram", "storage"]),
        ]
        unique_together = [("brand", "model")]

    def __str__(self) -> str:
        return f"{self.brand} {self.model}"

    @property
    def full_name(self) -> str:
        return f"{self.brand} {self.model}"
