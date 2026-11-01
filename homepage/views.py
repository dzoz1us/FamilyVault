from django.http import HttpResponse


def page(title, content):
    """Единый HTML-каркас для всех страниц проекта."""
    bootstrap = "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"  # noqa: E501
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <link rel="stylesheet" href="{bootstrap}">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-light bg-light mb-4">
        <div class="container">
            <a class="navbar-brand" href="/">FamilyVault</a>
            <div class="navbar-nav">
                <a class="nav-link" href="/">Главная</a>
                <a class="nav-link" href="/documents/">Документы</a>
            </div>
        </div>
    </nav>
    <main class="container">
        {content}
    </main>
</body>
</html>"""


def index(request):
    """Главная страница."""
    content = """
    <div class="p-5 mb-4 bg-light rounded-3">
        <h1 class="display-5 fw-bold">FamilyVault</h1>
        <p class="col-md-8 fs-4">
        Система хранения семейных документов. Веб-версия.</p>
        <a href="/documents/" class="btn btn-primary btn-lg"
        >Перейти к документам</a>
    </div>
    """
    return HttpResponse(page("FamilyVault - Главная", content))


def page_not_found(request, exception):
    """Обработчик ошибки 404."""
    content = """
    <div class="text-center mt-5">
        <h1 class="text-danger">404 - Страница не найдена</h1>
        <p>Возможно, документ был удален или адрес введен неверно.</p>
        <a href="/" class="btn btn-primary mt-3">На главную</a>
    </div>
    """
    return HttpResponse(page("404 - Не найдено", content), status=404)
