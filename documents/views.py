from django.http import HttpResponse
from homepage.views import page
from storage import (load_documents, load_families,
                     load_categories, load_accesses)


def documents_list(request):
    """Страница со списком всех документов."""
    # Загружаем данные через функции ПР3
    families = load_families()
    categories = load_categories()
    accesses = load_accesses()
    documents = load_documents(families, categories, accesses)

    if not documents:
        content = (
            "<h1>Документы</h1>"
            "<p class='text-muted'>Список документов пока пуст.</p>"
        )
    else:
        items = ""
        for doc in documents:
            # Используем атрибуты объекта Document из ПР3
            items += f"""
            <li class="list-group-item d-flex
                justify-content-between align-items-center">
                <a href="/documents/{doc.id}/">{doc.title}</a>
                <span class="badge bg-secondary">{doc.access.level}</span>
            </li>
            """
        content = f"""
        <h1 class="mb-4">Все документы</h1>
        <ul class="list-group">{items}</ul>
        """

    return HttpResponse(page("FamilyVault - Документы", content))


def document_detail(request, doc_id):
    """Страница конкретного документа."""
    families = load_families()
    categories = load_categories()
    accesses = load_accesses()
    documents = load_documents(families, categories, accesses)

    # Ищем нужный документ по ID
    document = next((d for d in documents if d.id == doc_id), None)
    if document is None:
        # Если документа нет - отдаем 404
        content = (
            "<h1 class='text-danger'>"
            f"Документ с ID {doc_id} не найден"
            "</h1>"
        )
        return HttpResponse(page("Документ не найден", content), status=404)

    # Формируем карточку документа
    content = f"""
    <div class="card mt-4">
        <div class="card-header">
            <h2>{document.title}</h2>
        </div>
        <div class="card-body">
            content = (
                '<p class="card-text"><strong>ID документа:</strong> '
                f"{document.id}"
                "</p>"
            )
            content = (
                '<p class="card-text"><strong>Семья:</strong> '
                f"{document.family.name}"
                "</p>"
            )
            <p class="card-text"><strong>Категория:</strong>
            {document.category.name}</p>
            content = (
                '<p class="card-text">'
                "<strong>Уровень доступа:</strong> "
                '<span class="badge bg-info text-dark">'
                f"{document.access.level}"
                "</span></p>"
            )
            content = (
                '<p class="card-text"><strong>Дата добавления:</strong> '
                f"{document.date_added}"
                "</p>"
            )
            content = (
                '<a href="/documents/" class="btn btn-outline-secondary mt-3">'
                "&larr; Назад к списку</a>"
            )
        </div>
    </div>
    """
    return HttpResponse(page(document.title, content))
