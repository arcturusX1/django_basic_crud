from rest_framework import serializers  # Import serializers module from Django REST Framework to handle serialization
from .models import Book  # Import the Book model to define how it should be serialized

# Serializer for the Book model
class BookSerializer(serializers.ModelSerializer):  # Inherits from ModelSerializer to automatically generate fields from the Book model
    class Meta:
        model = Book  # Specifies the model to be serialized
        fields = '__all__'  # Includes all fields from the Book model in the serialized output