from rest_framework import generics  # Import generic views from Django REST Framework for common CRUD operations
from .models import Book  # Import the Book model to interact with book records in the database
from .serializers import BookSerializer  # Import the BookSerializer to convert Book instances to and from JSON
from django.shortcuts import render,redirect
from .forms import BookForm

# View for listing all books and creating a new book
class BookListCreateView(generics.ListCreateAPIView):  # Inherits from DRF's ListCreateAPIView for GET (list) and POST (create)
    queryset = Book.objects.all()  # Specifies the queryset of all Book objects to be used by this view
    serializer_class = BookSerializer  # Specifies the serializer to convert Book objects to and from JSON

# View for retrieving, updating, and deleting a specific book
class BookDetailView(generics.RetrieveUpdateDestroyAPIView):  # Inherits from DRF's RetrieveUpdateDestroyAPIView for GET, PUT/PATCH, DELETE
    queryset = Book.objects.all()  # Specifies the queryset of all Book objects to be used by this view
    serializer_class = BookSerializer  # Specifies the serializer to convert Book objects to and from JSON

def book_list_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    elif request.method =='DELETE':
        book = Book.objects.delete(id)
    else:    
        form = BookForm()
    
    books = Book.objects.all() #grab all books
    return render(request, 'books/book_list.html', {'form': form, 'books': books})
