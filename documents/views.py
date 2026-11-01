from django.shortcuts import render
from storage import (
                    load_documents, load_families,
                    load_categories, load_accesses)


def documents_list(request):
    families = load_families()
    categories = load_categories()
    accesses = load_accesses()
    documents = load_documents(families, categories, accesses)

    context = {
        'documents': documents
    }
    return render(request, 'documents/document_list.html', context)


def document_detail(request, doc_id):
    families = load_families()
    categories = load_categories()
    accesses = load_accesses()
    documents = load_documents(families, categories, accesses)

    document = next((d for d in documents if d.id == doc_id), None)

    context = {
        'document': document
    }
    return render(
        request,
        'documents/document_detail.html',
        context,
        status=404 if document is None else 200
    )
