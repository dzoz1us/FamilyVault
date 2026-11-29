from datetime import date, timedelta

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from .forms import DocumentForm, DocumentFilterForm
from .models import Access, Category, Document, Family


class DocumentFormsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.family = Family.objects.create(name="Семья Ивановых")
        cls.category = Category.objects.create(name="Личные документы")
        cls.access = Access.objects.create(level="Для всех")

        cls.document = Document.objects.create(
            title="Паспорт",
            family=cls.family,
            category=cls.category,
            access=cls.access,
            date_added=date.today(),
        )

    def valid_document_data(self, **overrides):
        data = {
            "title": "Свидетельство о рождении",
            "family": self.family.pk,
            "category": self.category.pk,
            "access": self.access.pk,
            "date_added": date.today().isoformat(),
        }
        data.update(overrides)
        return data

    def test_document_form_is_valid(self):
        form = DocumentForm(data=self.valid_document_data())
        self.assertTrue(form.is_valid(), form.errors)

    def test_document_form_rejects_empty_title(self):
        form = DocumentForm(
            data=self.valid_document_data(title="   ")
        )
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_document_form_rejects_future_date(self):
        future_date = date.today() + timedelta(days=1)

        form = DocumentForm(
            data=self.valid_document_data(
                date_added=future_date.isoformat()
            )
        )
        self.assertFalse(form.is_valid())
        self.assertIn("date_added", form.errors)

    def test_document_form_rejects_wrong_file_extension(self):
        uploaded_file = SimpleUploadedFile(
            "malware.exe",
            b"test content",
            content_type="application/octet-stream",
        )

        form = DocumentForm(
            data=self.valid_document_data(),
            files={"attachment": uploaded_file},
        )

        self.assertFalse(form.is_valid())
        self.assertIn("attachment", form.errors)

    def test_filter_form_accepts_valid_filters(self):
        form = DocumentFilterForm(
            data={
                "search": "Паспорт",
                "family": str(self.family.pk),
                "sort": "title",
            }
        )

        self.assertTrue(form.is_valid(), form.errors)


class DocumentViewsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.family = Family.objects.create(name="Семья Петровых")
        cls.category = Category.objects.create(name="Договоры")
        cls.access = Access.objects.create(level="Для всех")

        cls.document = Document.objects.create(
            title="Договор аренды",
            family=cls.family,
            category=cls.category,
            access=cls.access,
            date_added=date.today(),
        )

    def test_document_list_page_opens(self):
        response = self.client.get(reverse("documents:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Договор аренды")

    def test_document_list_filters_by_search(self):
        response = self.client.get(
            reverse("documents:list"),
            {"search": "Договор"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Договор аренды")

    def test_document_detail_page_opens(self):
        response = self.client.get(
            reverse(
                "documents:detail",
                kwargs={"doc_id": self.document.pk},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Договор аренды")

    def test_document_create_page_opens(self):
        response = self.client.get(reverse("documents:create"))

        self.assertEqual(response.status_code, 200)

    def test_document_can_be_created(self):
        response = self.client.post(
            reverse("documents:create"),
            {
                "title": "Новый договор",
                "family": self.family.pk,
                "category": self.category.pk,
                "access": self.access.pk,
                "date_added": date.today().isoformat(),
            },
        )

        self.assertEqual(Document.objects.count(), 2)
        created = Document.objects.get(title="Новый договор")

        self.assertRedirects(
            response,
            reverse(
                "documents:detail",
                kwargs={"doc_id": created.pk},
            ),
        )

    def test_document_can_be_edited(self):
        response = self.client.post(
            reverse(
                "documents:edit",
                kwargs={"doc_id": self.document.pk},
            ),
            {
                "title": "Изменённый договор",
                "family": self.family.pk,
                "category": self.category.pk,
                "access": self.access.pk,
                "date_added": date.today().isoformat(),
            },
        )

        self.document.refresh_from_db()

        self.assertEqual(
            self.document.title,
            "Изменённый договор",
        )
        self.assertEqual(response.status_code, 302)
