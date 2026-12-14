from django_filters import rest_framework as filters
from .models import Movie


class MoviesFilter(filters.FilterSet):
    keyword = filters.CharFilter(field_name='title', lookup_expr='icontains')
    min_rating = filters.NumberFilter(field_name='rating', lookup_expr='gte')
    year = filters.NumberFilter(field_name='release_year')

    class Meta:
        model = Movie
        fields = ['keyword', 'min_rating', 'year', 'genre', 'director']