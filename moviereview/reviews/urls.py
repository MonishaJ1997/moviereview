from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewViewSet, GenreViewSet, home

router = DefaultRouter()
router.register(r'movies', MovieViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'genres', GenreViewSet)

urlpatterns = [
    path('', home, name="home"),
    path('api/', include(router.urls)),
]
