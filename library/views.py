from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer


# NUEVO
class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


# NUEVO
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    # IMPORTANTE
    filter_backends = [SearchFilter]

    # IMPORTANTE
    search_fields = ['title', 'genre']