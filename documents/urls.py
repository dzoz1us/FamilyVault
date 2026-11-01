from django.urls import path
from . import views

urlpatterns = [
    path('', views.documents_list, name='documents_list'),
    path('<int:doc_id>/', views.document_detail, name='document_detail'),
]
