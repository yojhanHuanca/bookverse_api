from rest_framework import serializers
from .models import Author, Book


# NUEVO
class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


# NUEVO
class BookSerializer(serializers.ModelSerializer):

    # EXTRA (+1 punto)
    author_name = serializers.CharField(
        source='author.name',
        read_only=True
    )

    class Meta:
        model = Book
        fields = '__all__'