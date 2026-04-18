from celery import shared_task
from .scraper import scrape_books
from books.models import Book
from rag.ai_engine import generate_summary,classify_genre
from rag.embedding_service import add_book_embeddings

@shared_task
def scrape_task():

    data=scrape_books()

    for b in data:

        summary=generate_summary(b["description"])
        genre=classify_genre(b["description"])

        book=Book.objects.create(
            title=b["title"],
            author="Unknown",
            description=b["description"],
            summary=summary,
            genre=genre,
            book_url=b["url"]
        )

        add_book_embeddings(book.id,b["description"])