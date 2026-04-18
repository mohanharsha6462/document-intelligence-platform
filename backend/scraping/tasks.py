# scraping/tasks.py

import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer

from books.models import Book


# -----------------------------
# Load embedding model (once)
# -----------------------------
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


# -----------------------------
# Helper: Extract text from URL
# -----------------------------
def extract_text_from_url(url: str) -> str:
    """
    Downloads webpage and extracts readable text
    """

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # remove scripts/styles
        for tag in soup(["script", "style", "noscript"]):
            tag.extract()

        text = soup.get_text(separator=" ", strip=True)

        return text

    except Exception as e:
        print(f"Error scraping URL: {e}")
        return ""


# -----------------------------
# Helper: Create embedding
# -----------------------------
def generate_embedding(text: str):
    """
    Convert text → vector embedding
    """
    if not text:
        return None

    embedding = model.encode(text)

    return embedding.tolist()


# -----------------------------
# MAIN SCRAPING TASK
# -----------------------------
def scrape_task(book_id: int):
    """
    Background task:
    1. Get book
    2. Scrape content
    3. Generate embedding
    4. Save results
    """

    try:
        book = Book.objects.get(id=book_id)

        print(f"Scraping started for: {book.title}")

        # 1. Scrape content
        content = extract_text_from_url(book.source_url)

        if not content:
            print("No content found")
            return

        # 2. Create embedding
        embedding = generate_embedding(content)

        # 3. Save data
        book.content = content[:5000]  # avoid huge DB text
        book.embedding = embedding
        book.processed = True

        book.save()

        print("Scraping + embedding completed")

    except Book.DoesNotExist:
        print("Book not found")

    except Exception as e:
        print(f"Task failed: {e}")  