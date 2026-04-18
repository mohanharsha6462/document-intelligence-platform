from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse

def api_root(request):
    return JsonResponse({
        "message": "Document Intelligence API",
        "endpoints": {
            "books": "/api/books/",
            "upload": "/api/upload/",
            "ask": "/api/ask/",
            "admin": "/admin/"
        }
    })

urlpatterns = [
    path('', api_root),  # Root API info
    path('admin/', admin.site.urls),

    # API ROUTES
    path('api/', include('books.urls')),
]

# media files
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
