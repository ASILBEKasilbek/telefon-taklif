from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Phone",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("brand", models.CharField(db_index=True, max_length=100)),
                ("model", models.CharField(max_length=200)),
                ("price", models.DecimalField(db_index=True, decimal_places=2, max_digits=12)),
                ("ram", models.PositiveIntegerField(help_text="RAM in GB")),
                ("storage", models.PositiveIntegerField(help_text="Storage in GB")),
                ("processor", models.CharField(max_length=200)),
                ("gpu", models.CharField(blank=True, max_length=200)),
                ("battery", models.PositiveIntegerField(help_text="Battery capacity in mAh")),
                ("charging_speed", models.PositiveIntegerField(default=0, help_text="Charging speed in W")),
                ("screen_size", models.DecimalField(decimal_places=2, help_text="Inches", max_digits=4)),
                ("display_type", models.CharField(max_length=100)),
                ("refresh_rate", models.PositiveIntegerField(default=60, help_text="Hz")),
                ("main_camera", models.CharField(max_length=200)),
                ("front_camera", models.CharField(blank=True, max_length=100)),
                ("operating_system", models.CharField(max_length=100)),
                ("release_date", models.DateField(blank=True, null=True)),
                ("supports_5g", models.BooleanField(default=False)),
                ("nfc", models.BooleanField(default=False)),
                ("water_resistance", models.CharField(blank=True, max_length=50)),
                ("description", models.TextField(blank=True)),
                ("images", models.JSONField(blank=True, default=list)),
                ("embedding", models.JSONField(blank=True, null=True)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "db_table": "phones",
                "ordering": ["-created_at"],
                "indexes": [
                    models.Index(fields=["brand", "price"], name="phones_brand_price_idx"),
                    models.Index(fields=["ram", "storage"], name="phones_ram_storage_idx"),
                ],
                "unique_together": {("brand", "model")},
            },
        ),
    ]
