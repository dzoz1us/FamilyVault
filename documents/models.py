from django.db import models


class Family(models.Model):
    name = models.CharField("Название семьи", max_length=150)

    class Meta:
        db_table = "families"
        ordering = ["name"]
        verbose_name = "Семья"
        verbose_name_plural = "Семьи"

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField("Название категории", max_length=150)

    class Meta:
        db_table = "categories"
        ordering = ["name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Access(models.Model):
    level = models.CharField("Уровень доступа", max_length=100)

    class Meta:
        db_table = "accesses"
        ordering = ["level"]
        verbose_name = "Уровень доступа"
        verbose_name_plural = "Уровни доступа"

    def __str__(self):
        return self.level


class Document(models.Model):
    title = models.CharField("Название документа", max_length=255)

    family = models.ForeignKey(
        Family,
        on_delete=models.PROTECT,
        related_name="documents",
        verbose_name="Семья",
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="documents",
        verbose_name="Категория",
    )

    access = models.ForeignKey(
        Access,
        on_delete=models.PROTECT,
        related_name="documents",
        verbose_name="Уровень доступа",
    )

    date_added = models.DateField("Дата добавления")

    attachment = models.FileField(
        "Файл документа",
        upload_to="documents/%Y/%m/",
        blank=True,
        null=True,
    )

    class Meta:
        db_table = "orm_documents"
        ordering = ["id"]
        verbose_name = "Документ"
        verbose_name_plural = "Документы"

    def __str__(self):
        return self.title
