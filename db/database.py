import sqlite3

DB_PATH = "data/familyvault.sqlite"


def get_connection():
    """Создает соединение с БД и включает проверку внешних ключей."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    # Позволяет обращаться к полям по именам (row['name']), а не по индексам
    conn.row_factory = sqlite3.Row
    return conn
