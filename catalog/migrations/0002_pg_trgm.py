"""Глава 3: расширение pg_trgm для триграммного поиска (PostgreSQL)."""
from django.db import connection, migrations


def enable_trigram(apps, schema_editor):
    if connection.vendor == "postgresql":
        with connection.cursor() as cur:
            cur.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")


class Migration(migrations.Migration):
    dependencies = [("catalog", "0001_initial")]
    operations = [migrations.RunPython(enable_trigram, migrations.RunPython.noop)]
