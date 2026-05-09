from rest_framework.routers import DefaultRouter
from .views import AuthorViewSet, BookViewSet


router = DefaultRouter()

# NUEVO
router.register(r'authors', AuthorViewSet)

# NUEVO
router.register(r'books', BookViewSet)

urlpatterns = router.urls