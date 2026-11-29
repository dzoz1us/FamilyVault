import sqlite3

from pathlib import Path

from django.db import transaction
from django.utils.dateparse import parse_date

from documents.models import Family, Category, Access, Document


BASE_DIR = Path.cwd()
OLD_DB = BASE_DIR / "data" / "familyvault.sqlite"


@transaction.atomic
def import_data():
    connection = sqlite3.connect(OLD_DB)
    connection.row_factory = sqlite3.Row

    try:
        families = connection.execute(
            "SELECT id, name FROM families"
        ).fetchall()

        categories = connection.execute(
            "SELECT id, name FROM categories"
        ).fetchall()

        accesses = connection.execute(
            "SELECT id, level FROM accesses"
        ).fetchall()

        documents = connection.execute(
            """
            SELECT id, title, family_id,
                   category_id, access_id, date_added
            FROM documents
            """
        ).fetchall()

        for item in families:
            Family.objects.update_or_create(
                id=item["id"],
                defaults={"name": item["name"]}
            )

        for item in categories:
            Category.objects.update_or_create(
                id=item["id"],
                defaults={"name": item["name"]}
            )

        for item in accesses:
            Access.objects.update_or_create(
                id=item["id"],
                defaults={"level": item["level"]}
            )

        for item in documents:
            date_value = parse_date(item["date_added"])

            if date_value is None:
                raise ValueError(
                    f"Некорректная дата документа {item['id']}"
                )

            Document.objects.update_or_create(
                id=item["id"],
                defaults={
                    "title": item["title"],
                    "family_id": item["family_id"],
                    "category_id": item["category_id"],
                    "access_id": item["access_id"],
                    "date_added": date_value,
                }
            )

        print("Импорт успешно завершён!")

        print("Семей:", Family.objects.count())
        print("Категорий:", Category.objects.count())
        print("Уровней доступа:", Access.objects.count())
        print("Документов:", Document.objects.count())

    finally:
        connection.close()
