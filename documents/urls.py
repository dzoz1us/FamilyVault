from django.urls import path
from . import views

app_name = "documents"

urlpatterns = [
    path("", views.documents_list, name="list"),
    path("create/", views.document_create, name="create"),
    path("<int:doc_id>/edit/", views.document_edit, name="edit"),
    path("<int:doc_id>/", views.document_detail, name="detail"),
    path("statistics/", views.statistics, name="statistics"),
]
