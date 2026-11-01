from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('homepage.urls')),
    path('documents/', include('documents.urls')),
]

# Подключаем наш собственный обработчик 404
handler404 = "homepage.views.page_not_found"
