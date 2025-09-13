from rest_framework.pagination import LimitOffsetPagination

class MoviePagination(LimitOffsetPagination):
    default_limit = 5    # number of movies per page by default
    max_limit = 20       # max movies per page
