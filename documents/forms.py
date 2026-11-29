from pathlib import Path

from django import forms
from django.utils import timezone

from .models import Access, Category, Document, Family


class DocumentFilterForm(forms.Form):
    search = forms.CharField(
        label="Поиск по названию",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Название документа",
            }
        ),
    )

    advanced_search = forms.CharField(
        label="Поиск по всем полям",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Документ, семья или категория",
            }
        ),
    )

    family = forms.ModelChoiceField(
        label="Семья",
        queryset=Family.objects.order_by("name"),
        required=False,
        empty_label="Все семьи",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    category = forms.ModelChoiceField(
        label="Категория",
        queryset=Category.objects.order_by("name"),
        required=False,
        empty_label="Все категории",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    access = forms.ModelChoiceField(
        label="Уровень доступа",
        queryset=Access.objects.order_by("level"),
        required=False,
        empty_label="Все уровни",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    public_only = forms.BooleanField(
        label="Только общедоступные документы",
        required=False,
    )

    sort = forms.ChoiceField(
        label="Сортировка",
        required=False,
        choices=[
            ("id", "По ID"),
            ("title", "По названию"),
            ("date", "По дате добавления"),
            ("family", "По семье"),
            ("category", "По категории"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )


class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = (
            "title",
            "family",
            "category",
            "access",
            "date_added",
            "attachment",
        )

        labels = {
            "title": "Название документа",
            "family": "Семья",
            "category": "Категория",
            "access": "Уровень доступа",
            "date_added": "Дата добавления",
            "attachment": "Файл документа",
        }

        help_texts = {
            "title": "Укажите понятное название документа.",
            "attachment": (
                "Допустимы PDF, DOC, DOCX, JPG и PNG. "
                "Максимальный размер — 10 МБ."
            ),
        }

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например, Паспорт",
                }
            ),
            "family": forms.Select(
                attrs={"class": "form-select"}
            ),
            "category": forms.Select(
                attrs={"class": "form-select"}
            ),
            "access": forms.Select(
                attrs={"class": "form-select"}
            ),
            "date_added": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
            "attachment": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()

        if not title:
            raise forms.ValidationError(
                "Название документа не может быть пустым."
            )

        return title

    def clean_date_added(self):
        date_added = self.cleaned_data["date_added"]

        if date_added > timezone.localdate():
            raise forms.ValidationError(
                "Дата добавления не может находиться в будущем."
            )

        return date_added

    def clean_attachment(self):
        attachment = self.cleaned_data.get("attachment")

        if not attachment:
            return attachment

        allowed_extensions = {
            ".pdf",
            ".doc",
            ".docx",
            ".jpg",
            ".jpeg",
            ".png",
        }

        extension = Path(attachment.name).suffix.lower()

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                "Недопустимый формат файла."
            )

        if attachment.size > 10 * 1024 * 1024:
            raise forms.ValidationError(
                "Размер файла не должен превышать 10 МБ."
            )

        return attachment
