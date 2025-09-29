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
    if request.method == 'POST':  # Check if the request is a POST (form submission)
        if 'delete_id' in request.POST:  # If the form contains 'delete_id', it's a delete request
            Book.objects.filter(id=request.POST['delete_id']).delete()  # Delete the book with the given ID
            return redirect('book_list')  # Redirect to the book list page after deletion
        else:
            form = BookForm(request.POST)  # Create a form instance with POST data
            if form.is_valid():  # Validate the form
                form.save()  # Save the new book to the database
                return redirect ('book_list')  # Redirect to the book list page after adding
    else:    
        form = BookForm()  # Create an empty form for GET requests
    
    books = Book.objects.all()  # Retrieve all books from the database
    return render(request, 'books/book_list.html', {'form': form, 'books': books})  # Render the template with the form and books
