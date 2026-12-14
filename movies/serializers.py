from rest_framework import serializers
from .models import Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'
        read_only_fields = ['user', 'createdAt']

    def validate_rating(self, value):
        if value < 0 or value > 10:
            raise serializers.ValidationError("La note doit être entre 0 et 10.")
        return value

    def validate_release_year(self, value):
        if value < 1888 or value > 2100:
            raise serializers.ValidationError("Année de sortie invalide.")
        return value