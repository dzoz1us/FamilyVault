import json
from db.database import get_connection

FAMILIES_FILE = "data/families.json"
CATEGORIES_FILE = "data/categories.json"
ACCESSES_FILE = "data/accesses.json"
DOCUMENTS_FILE = "data/documents.json"


def load_json(filename):
    try:
        with open(filename, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def import_data():
    """Импортирует данные из JSON в SQLite."""
    conn = get_connection()
    try:
        # Импорт семей
        families = load_json(FAMILIES_FILE)
        conn.executemany(
            "INSERT OR IGNORE INTO families (id, name) VALUES (?, ?)",
            [(f["id"], f["name"]) for f in families]
        )

        # Импорт категорий
        categories = load_json(CATEGORIES_FILE)
        conn.executemany(
            "INSERT OR IGNORE INTO categories (id, name) VALUES (?, ?)",
            [(c["id"], c["name"]) for c in categories]
        )

        # Импорт уровней доступа
        accesses = load_json(ACCESSES_FILE)
        conn.executemany(
            "INSERT OR IGNORE INTO accesses (id, level) VALUES (?, ?)",
            [(a["id"], a["level"]) for a in accesses]
        )

        # Импорт документов
        documents = load_json(DOCUMENTS_FILE)
        conn.executemany(
            """INSERT OR IGNORE INTO documents
               (id, title, family_id, category_id, access_id, date_added)
               VALUES (?, ?, ?, ?, ?, ?)""",
            [
                (
                    d["id"],
                    d["title"],
                    d["family_id"],
                    d["category_id"],
                    d["access_id"],
                    d["date_added"]
                )
                for d in documents
            ]
        )

        conn.commit()
        print("✅ Данные успешно импортированы в SQLite!")
    except Exception as e:
        conn.rollback()
        print(f"❌ Ошибка импорта: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    import_data()
