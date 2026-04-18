from django.shortcuts import render

# Create your views here.
from scraping.tasks import scrape_task

def upload_book(request):
    book = Book.objects.create(
        title="Sample",
        source_url="https://example.com"
    )

    scrape_task(book.id)

    return JsonResponse({"status": "started"})