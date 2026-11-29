from django.core.paginator import Paginator
from django.db.models import Count, F, Q
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone

from .forms import DocumentFilterForm, DocumentForm
from .models import Document, Family


def documents_list(request):
    filter_form = DocumentFilterForm(request.GET or None)
    documents_data = Document.objects.select_related(
        "family", "category", "access"
    )

    family_id = ""
    category_id = ""
    access_id = ""
    search = ""
    advanced_search = ""
    public_only = False
    sort = "id"

    if filter_form.is_valid():
        data = filter_form.cleaned_data

        family = data.get("family")
        category = data.get("category")
        access = data.get("access")

        family_id = family.pk if family else ""
        category_id = category.pk if category else ""
        access_id = access.pk if access else ""

        search = data.get("search", "").strip()
        advanced_search = data.get("advanced_search", "").strip()
        public_only = data.get("public_only", False)
        sort = data.get("sort") or "id"

        if family:
            documents_data = documents_data.filter(family=family)

        if category:
            documents_data = documents_data.filter(category=category)

        if access:
            documents_data = documents_data.filter(access=access)

        if public_only:
            documents_data = documents_data.exclude(
                access__level__iexact="Приватный"
            )

        if search:
            documents_data = documents_data.filter(
                title__icontains=search
            )

        if advanced_search:
            documents_data = documents_data.filter(
                Q(title__icontains=advanced_search)
                | Q(family__name__icontains=advanced_search)
                | Q(category__name__icontains=advanced_search)
                | Q(access__level__icontains=advanced_search)
            )

    sort_fields = {
        "id": "id",
        "title": "title",
        "date": "date_added",
        "family": "family__name",
        "category": "category__name",
    }

    documents_data = documents_data.order_by(
        sort_fields.get(sort, "id"),
        "id",
    )[:1000]

    paginator = Paginator(documents_data, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    total_documents = Document.objects.count()

    context = {
        "documents": page_obj,
        "page_obj": page_obj,
        "filter_form": filter_form,
        "family_id": family_id,
        "category_id": category_id,
        "access_id": access_id,
        "search": search,
        "advanced_search": advanced_search,
        "public_only": public_only,
        "sort": sort,
        "total_documents": total_documents,
    }

    return render(request, "documents/document_list.html", context)


def document_detail(request, doc_id):
    document = get_object_or_404(
        Document.objects.select_related(
            "family", "category", "access"
        ),
        id=doc_id,
    )

    return render(
        request,
        "documents/document_detail.html",
        {"document": document},
    )


def document_create(request):
    if request.method == "POST":
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save()
            return redirect("documents:detail", doc_id=document.pk)
    else:
        form = DocumentForm(
            initial={"date_added": timezone.localdate()}
        )

    return render(
        request,
        "documents/document_form.html",
        {"form": form, "is_edit": False},
    )


def document_edit(request, doc_id):
    document = get_object_or_404(Document, pk=doc_id)

    if request.method == "POST":
        form = DocumentForm(
            request.POST,
            request.FILES,
            instance=document,
        )
        if form.is_valid():
            document = form.save()
            return redirect("documents:detail", doc_id=document.pk)
    else:
        form = DocumentForm(instance=document)

    return render(
        request,
        "documents/document_form.html",
        {
            "form": form,
            "document": document,
            "is_edit": True,
        },
    )


def statistics(request):
    stats_data = (
        Family.objects
        .annotate(doc_count=Count("documents"))
        .annotate(family_name=F("name"))
        .values("family_name", "doc_count")
        .order_by("-doc_count", "family_name")
    )

    total_documents = Document.objects.count()

    return render(
        request,
        "documents/statistics.html",
        {
            "stats": stats_data,
            "total_documents": total_documents,
        },
    )
