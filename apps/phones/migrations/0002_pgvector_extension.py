from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("phones", "0001_initial"),
    ]

    operations = [
        migrations.RunSQL(
            sql="CREATE EXTENSION IF NOT EXISTS vector;",
            reverse_sql="DROP EXTENSION IF EXISTS vector;",
        ),
        migrations.RunSQL(
            sql="""
                ALTER TABLE phones
                ADD COLUMN IF NOT EXISTS search_vector vector(384);
            """,
            reverse_sql="ALTER TABLE phones DROP COLUMN IF EXISTS search_vector;",
        ),
    ]
