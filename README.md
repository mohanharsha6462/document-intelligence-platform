# Document Intelligence Platform

A full-stack web application that processes book data and enables intelligent querying using AI/RAG integration.

## Features

- **Book Data Collection**: Automated scraping of book data from web sources
- **AI-Powered Insights**: Generate summaries, genre classification, and recommendations
- **RAG Pipeline**: Intelligent question-answering over book content
- **Modern UI**: Clean React/Next.js frontend with Tailwind CSS
- **REST API**: Comprehensive backend API with Django REST Framework

## Tech Stack

### Backend
- **Django REST Framework** - API development
- **MySQL** - Primary database for metadata
- **ChromaDB/FAISS** - Vector storage for embeddings
- **Celery** - Background task processing
- **Sentence Transformers** - Text embeddings
- **Selenium** - Web scraping automation

### Frontend
- **Next.js 16** - React framework
- **Tailwind CSS** - Styling
- **TypeScript** - Type safety

### AI/ML
- **OpenAI API** or **LM Studio** - LLM integration
- **Sentence Transformers** - Embedding generation
- **FAISS/ChromaDB** - Vector search

## Screenshots

### 1. Library Page - Book Listing
![Library Page](screenshots/library.png)
*Main dashboard showing all uploaded books with metadata*

### 2. Book Detail Page
![Book Detail](screenshots/book-detail.png)
*Detailed view of individual book with AI-generated insights*

### 3. Upload Page
![Upload Page](screenshots/upload.png)
*File upload interface for processing new books*

### 4. Q&A Interface
![Q&A Page](screenshots/qa.png)
*Question-answering interface with RAG-powered responses*

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- MySQL 8.0+
- Redis (for Celery)
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd document-intelligence
   ```

2. **Setup Python virtual environment**
   ```bash
   cd backend
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup MySQL database**
   ```sql
   CREATE DATABASE document_intelligence;
   CREATE USER 'doc_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON document_intelligence.* TO 'doc_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

5. **Configure environment variables**
   Create `backend/config/.env` file:
   ```env
   DEBUG=True
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=mysql://doc_user:password@localhost/document_intelligence
   REDIS_URL=redis://localhost:6379/0

   # AI Configuration (choose one)
   OPENAI_API_KEY=your-openai-key
   # OR for LM Studio
   LM_STUDIO_URL=http://localhost:1234/v1
   ```

6. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Start Redis server** (in separate terminal)
   ```bash
   redis-server
   ```

8. **Start Celery worker** (in separate terminal)
   ```bash
   celery -A config worker --loglevel=info
   ```

9. **Start Django server**
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd ../frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure API endpoint** (if needed)
   Update `src/services/api.ts` if backend is not on `http://127.0.0.1:8000`

4. **Start development server**
   ```bash
   npm run dev
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://127.0.0.1:8000
   - Admin: http://127.0.0.1:8000/admin/

## API Documentation

### Books API

#### GET /api/books/
List all uploaded books.

**Response:**
```json
[
  {
    "id": 1,
    "title": "Artificial Intelligence Basics",
    "author": "John Doe",
    "description": "Introduction to AI concepts",
    "genre": "Technology",
    "rating": 4.5,
    "source_url": "https://example.com/ai-book",
    "summary": "AI-generated summary...",
    "created_at": "2026-04-18T10:00:00Z"
  }
]
```

#### GET /api/books/{id}/
Get detailed information about a specific book.

#### POST /api/upload/
Upload and process a new book.

**Request:**
```json
{
  "title": "Book Title",
  "url": "https://source-url.com"
}
```

**Response:**
```json
{
  "message": "Book uploaded successfully",
  "book_id": 1
}
```

#### POST /api/ask/
Ask questions about books using RAG.

**Request:**
```json
{
  "question": "What are the main concepts in artificial intelligence?"
}
```

**Response:**
```json
{
  "answer": "The main concepts in artificial intelligence include machine learning, neural networks, natural language processing...",
  "sources": [
    {
      "book_id": 1,
      "title": "Artificial Intelligence Basics",
      "chunk": "relevant text chunk..."
    }
  ]
}
```

## Sample Questions and Answers

### Question 1: "What is machine learning?"
**Answer:** Machine learning is a subset of artificial intelligence that enables systems to automatically learn and improve from experience without being explicitly programmed. It involves algorithms that can identify patterns in data and make predictions or decisions based on those patterns.

### Question 2: "Can you recommend books similar to 'Deep Learning'?"
**Answer:** Based on your interest in 'Deep Learning', I recommend:
- "Pattern Recognition and Machine Learning" by Christopher Bishop
- "Neural Networks and Deep Learning" by Michael Nielsen
- "Deep Learning with Python" by François Chollet

These books cover similar topics in neural networks, machine learning algorithms, and practical implementations.

### Question 3: "What are the key differences between AI and machine learning?"
**Answer:** Artificial Intelligence (AI) is a broad field focused on creating systems that can perform tasks that typically require human intelligence. Machine Learning (ML) is a specific approach within AI that involves training algorithms on data to make predictions or decisions without explicit programming. While all ML is AI, not all AI uses machine learning - some AI systems use rule-based approaches or expert systems.

## Project Structure

```
document-intelligence/
├── backend/
│   ├── books/           # Books app
│   ├── config/          # Django settings
│   ├── rag/            # RAG pipeline
│   ├── scraping/       # Web scraping
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/        # Next.js pages
│   │   ├── components/ # React components
│   │   └── services/   # API services
│   └── package.json
└── README.md
```

## Development

### Running Tests
```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm test
```

### Code Quality
- Backend: Black for formatting, Flake8 for linting
- Frontend: ESLint and Prettier

### Deployment
The application can be deployed using:
- Backend: Gunicorn + Nginx
- Frontend: Vercel or Netlify
- Database: AWS RDS or similar
- Vector DB: Pinecone or Weaviate

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- OpenAI for GPT models
- Hugging Face for transformers
- ChromaDB for vector storage
- Django REST Framework community