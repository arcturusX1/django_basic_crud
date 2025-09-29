from django.urls import path  # Import the path function to define URL patterns for the app
from .views import *  # Import all view classes and functions from the current app's views.py

urlpatterns = [
    path('', BookListCreateView.as_view(), name='book-list-create'),  # Route for listing all books and creating a new book
    path('<int:pk>/', BookDetailView.as_view(), name='book-detail'),  # Route for retrieving, updating, or deleting a specific book by its primary key
    path('book_list/', book_list_create, name="book_list")
]