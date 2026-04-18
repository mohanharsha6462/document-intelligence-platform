
from django.urls import path
from .views import book_list, get_book, upload_book, ask_question

urlpatterns = [
    path("books/", book_list),
    path("books/<int:book_id>/", get_book),
    path("upload/", upload_book),
    path("ask/", ask_question),
]