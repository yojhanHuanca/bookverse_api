from django.db import models


# NUEVO
class Author(models.Model):
    name = models.CharField(max_length=255)
    nationality = models.CharField(max_length=100)

    class Meta:
        ordering = ['id']  # IMPORTANTE

    def __str__(self):
        return self.name


# NUEVO
class Book(models.Model):
    title = models.CharField(max_length=255)
    publication_year = models.IntegerField()
    genre = models.CharField(max_length=100)

    # IMPORTANTE
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']  # IMPORTANTE

    def __str__(self):
        return self.title