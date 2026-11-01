import sqlite3
from django.shortcuts import render

DB_PATH = "data/familyvault.sqlite"


def documents_list(request):
    """Страница со списком всех документов (из БД)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    query = """
        SELECT d.id, d.title, d.date_added,
               f.name AS family_name,
               c.name AS category_name,
               a.level AS access_level
        FROM documents d
        JOIN families f ON d.family_id = f.id
        JOIN categories c ON d.category_id = c.id
        JOIN accesses a ON d.access_id = a.id
        ORDER BY d.id;
    """
    documents_data = conn.execute(query).fetchall()
    conn.close()

    return render(request, 'documents/document_list.html',
                  {'documents': documents_data})


def document_detail(request, doc_id):
    """Страница конкретного документа (из БД)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    query = """
        SELECT d.id, d.title, d.date_added,
               f.name AS family_name,
               c.name AS category_name,
               a.level AS access_level
        FROM documents d
        JOIN families f ON d.family_id = f.id
        JOIN categories c ON d.category_id = c.id
        JOIN accesses a ON d.access_id = a.id
        WHERE d.id = ?;
    """
    document = conn.execute(query, (doc_id,)).fetchone()
    conn.close()

    return render(
        request,
        'documents/document_detail.html',
        {'document': document},
        status=404 if document is None else 200,
    )


def statistics(request):
    """Страница статистики (Группировка)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    query = """
        SELECT f.name AS family_name, COUNT(d.id) AS doc_count
        FROM families f
        LEFT JOIN documents d ON f.id = d.family_id
        GROUP BY f.id, f.name
        ORDER BY doc_count DESC;
    """
    stats_data = conn.execute(query).fetchall()
    conn.close()

    return render(request, 'documents/statistics.html', {'stats': stats_data})
