from django.urls import path
from . import views

app_name = 'documents'

urlpatterns = [
    path('', views.documents_list, name='list'),
    path('<int:doc_id>/', views.document_detail, name='detail'),
    path('statistics/', views.statistics, name='statistics'),
]
