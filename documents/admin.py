from django.contrib import admin
from django.db.models import Count

from .models import Access, Category, Document, Family


class DocumentInline(admin.TabularInline):
    model = Document
    extra = 0
    show_change_link = True
    ordering = ("date_added", "title")


class DocumentCountMixin:
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.annotate(_documents_count=Count("documents"))

    @admin.display(description="Количество документов", ordering="_documents_count")
    def documents_count(self, obj):
        return obj._documents_count


@admin.register(Family)
class FamilyAdmin(DocumentCountMixin, admin.ModelAdmin):
    list_display = ("id", "name", "documents_count")
    search_fields = ("name",)
    ordering = ("name",)
    list_per_page = 25
    inlines = (DocumentInline,)


@admin.register(Category)
class CategoryAdmin(DocumentCountMixin, admin.ModelAdmin):
    list_display = ("id", "name", "documents_count")
    search_fields = ("name",)
    ordering = ("name",)
    list_per_page = 25
    inlines = (DocumentInline,)


@admin.register(Access)
class AccessAdmin(DocumentCountMixin, admin.ModelAdmin):
    list_display = ("id", "level", "documents_count")
    search_fields = ("level",)
    ordering = ("level",)
    list_per_page = 25
    inlines = (DocumentInline,)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "family",
        "category",
        "access",
        "date_added",
    )
    list_display_links = ("id", "title")
    search_fields = (
        "title",
        "family__name",
        "category__name",
        "access__level",
    )
    list_filter = (
        "family",
        "category",
        "access",
        "date_added",
    )
    ordering = ("-date_added", "title")
    date_hierarchy = "date_added"
    list_select_related = ("family", "category", "access")
    list_per_page = 25
