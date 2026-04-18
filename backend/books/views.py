from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book
from scraping.tasks import scrape_task

import json


# -----------------------------
# GET ALL BOOKS
# -----------------------------
def book_list(request):
    books = Book.objects.all().values()

    return JsonResponse(list(books), safe=False)


# -----------------------------
# GET SINGLE BOOK
# -----------------------------
def get_book(request, book_id):
    try:
        book = Book.objects.get(id=book_id)
        return JsonResponse({
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "description": book.description,
            "genre": book.genre,
            "rating": book.rating,
            "reviews": book.reviews,
            "source_url": book.source_url,
            "summary": book.summary,
        })
    except Book.DoesNotExist:
        return JsonResponse({"error": "Book not found"}, status=404)


# -----------------------------
# UPLOAD BOOK
# -----------------------------
@csrf_exempt
def upload_book(request):
    if request.method == "POST":

        title = request.POST.get("title", "Untitled")
        source_url = request.POST.get("url", "")

        book = Book.objects.create(
            title=title,
            source_url=source_url
        )

        # start processing
        scrape_task(book.id)

        return JsonResponse({
            "message": "Book uploaded successfully",
            "book_id": book.id
        })

    return JsonResponse({"error": "Invalid request"})


# -----------------------------
# ASK QUESTION
# -----------------------------
@csrf_exempt
def ask_question(request):
    if request.method == "POST":
        data = json.loads(request.body)
        question = data.get("question", "")

        # Placeholder response - replace with RAG logic
        answer = f"AI response for: {question}"

        return JsonResponse({"answer": answer})

    return JsonResponse({"error": "Invalid request"})