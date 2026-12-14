from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .filters import MoviesFilter
from .serializers import MovieSerializer
from .models import Movie


@api_view(['GET'])
def get_movies(request):
    filterset = MoviesFilter(request.GET, queryset=Movie.objects.all().order_by('id'))
    count = filterset.qs.count()

    resPerPage = 10
    paginator = PageNumberPagination()
    paginator.page_size = resPerPage
    queryset = paginator.paginate_queryset(filterset.qs, request)

    serializer = MovieSerializer(queryset, many=True)
    return Response({"count": count, "resPerPage": resPerPage, "movies": serializer.data})


@api_view(['GET'])
def get_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)
    serializer = MovieSerializer(movie)
    return Response({"movie": serializer.data})


@api_view(['POST'])
def new_movie(request):
    serializer = MovieSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = request.user if request.user.is_authenticated else None
    movie = serializer.save(user=user)
    return Response({"movie": MovieSerializer(movie).data}, status=status.HTTP_201_CREATED)


@api_view(['PUT', 'PATCH'])
def update_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)

    partial = request.method == 'PATCH'
    serializer = MovieSerializer(movie, data=request.data, partial=partial)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"movie": serializer.data})


@api_view(['DELETE'])
def delete_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)
    movie.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)