from rest_framework import serializers
from .models import Property, Review

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'guest_name', 'rating', 'comment', 'created_at']

class PropertySerializer(serializers.ModelSerializer):
    # This grabs all reviews related to this property and translates them using the ReviewSerializer
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'location', 'price_per_night', 'reviews', 'created_at']