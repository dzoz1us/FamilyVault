from django.core.paginator import Paginator
from django.db.models import Count, Q, F
from django.shortcuts import render, get_object_or_404

from .models import Document, Family, Category, Access


def documents_list(request):
    # 1. Получение всех документов.
    documents_data = Document.objects.all()

    # 2. Оптимизированная загрузка связанных моделей.
    documents_data = documents_data.select_related(
        "family", "category", "access"
    )

    # 3. Фильтрация по семье.
    family_id = request.GET.get("family", "").strip()
    if family_id.isdigit():
        documents_data = documents_data.filter(
            family_id=int(family_id)
        )

    # 4. Фильтрация по категории.
    category_id = request.GET.get("category", "").strip()
    if category_id.isdigit():
        documents_data = documents_data.filter(
            category_id=int(category_id)
        )

    # 5. Фильтрация по уровню доступа.
    access_id = request.GET.get("access", "").strip()
    if access_id.isdigit():
        documents_data = documents_data.filter(
            access_id=int(access_id)
        )

    # 6. Исключение приватных документов по запросу пользователя.
    public_only = request.GET.get("public_only", "")
    if public_only == "1":
        documents_data = documents_data.exclude(
            access__level__iexact="Приватный"
        )

    # 7. Поиск по названию документа.
    search = request.GET.get("search", "").strip()
    if search:
        documents_data = documents_data.filter(
            title__icontains=search
        )

    # 8. Поиск сразу по нескольким полям.
    advanced_search = request.GET.get(
        "advanced_search", ""
    ).strip()

    if advanced_search:
        documents_data = documents_data.filter(
            Q(title__icontains=advanced_search)
            | Q(family__name__icontains=advanced_search)
            | Q(category__name__icontains=advanced_search)
        )

    # 9. Сортировка по разрешённым полям.
    sort = request.GET.get("sort", "id")

    sort_fields = {
        "id": "id",
        "title": "title",
        "date": "date_added",
        "family": "family__name",
        "category": "category__name",
    }

    sort_field = sort_fields.get(sort, "id")

    # 10. Сортировка по одному и дополнительному полю.
    documents_data = documents_data.order_by(
        sort_field, "id"
    )

    # 11. Ограничение количества возвращаемых записей.
    documents_data = documents_data[:1000]

    # 12. Пагинация.
    paginator = Paginator(documents_data, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    # 13. Получение общего количества документов.
    total_documents = Document.objects.aggregate(
        total=Count("id")
    )["total"]

    context = {
        "documents": page_obj,
        "page_obj": page_obj,
        "families": Family.objects.order_by("name"),
        "categories": Category.objects.order_by("name"),
        "accesses": Access.objects.order_by("level"),
        "family_id": family_id,
        "category_id": category_id,
        "access_id": access_id,
        "search": search,
        "advanced_search": advanced_search,
        "public_only": public_only,
        "sort": sort,
        "total_documents": total_documents,
    }

    return render(
        request,
        "documents/document_list.html",
        context
    )


def document_detail(request, doc_id):
    # 14. Получение конкретного документа.
    document = get_object_or_404(
        Document.objects.select_related(
            "family", "category", "access"
        ),
        id=doc_id
    )

    return render(
        request,
        "documents/document_detail.html",
        {"document": document}
    )


def statistics(request):
    # 15. Подсчёт количества документов в каждой семье.
    stats_data = (
        Family.objects
        .annotate(doc_count=Count("documents"))
        .annotate(family_name=F("name"))
        .values("family_name", "doc_count")
        .order_by("-doc_count", "family_name")
    )

    # Дополнительная общая статистика.
    total_documents = Document.objects.aggregate(
        total=Count("id")
    )["total"]

    context = {
        "stats": stats_data,
        "total_documents": total_documents,
    }

    return render(
        request,
        "documents/statistics.html",
        context
    )
