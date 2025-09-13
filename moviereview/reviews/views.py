from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie, Review, Genre
from .serializers import MovieSerializer, ReviewSerializer, GenreSerializer
from .pagination import MoviePagination

# Home Page
def home(request):
    return render(request, "reviews/home.html")

# Movies API
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    pagination_class = MoviePagination
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "actors"]

# Reviews API
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["movie__title", "rating", "reviewer"]
    ordering_fields = ["rating", "date"]
    ordering = ["-date"]

# Genres API
class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    pagination_class = MoviePagination  # ✅ only movies paginated
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "actors"]
