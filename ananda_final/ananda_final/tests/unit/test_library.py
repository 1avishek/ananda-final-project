"""
Tests for the library module.
"""
import pytest
from src.library import Book, BookFactory, Library

def test_book_creation():
    """Test book creation."""
    book = Book("Test Title", "Test Author")
    assert book.title == "Test Title"
    assert book.author == "Test Author"
    
def test_book_to_dict():
    """Test converting a book to dictionary."""
    book = Book("Test Title", "Test Author")
    book_dict = book.to_dict()
    assert book_dict["title"] == "Test Title"
    assert book_dict["author"] == "Test Author"
    
def test_book_factory():
    """Test the book factory."""
    book = BookFactory.create_book("Factory Title", "Factory Author")
    assert book.title == "Factory Title"
    assert book.author == "Factory Author"
    assert isinstance(book, Book)

def test_library_add_book(monkeypatch):
    """Test adding a book."""
    # Mock user input
    inputs = ["Test Title", "Test Author"]
    monkeypatch.setattr('builtins.input', lambda _: inputs.pop(0))
    
    # Create a custom instance for testing
    library = Library()
    
    # Manually clear the books list and bypass load/save methods
    library.books = []
    original_load = library.load_library
    original_save = library.save_library
    library.load_library = lambda: None  # Do nothing on load
    library.save_library = lambda: None  # Do nothing on save
    
    # Test
    library.add_book()
    assert len(library.books) == 1
    assert library.books[0].title == "Test Title"
    
    # Restore original methods
    library.load_library = original_load
    library.save_library = original_save
    
def test_library_delete_book(monkeypatch):
    """Test deleting a book."""
    # Mock user input
    monkeypatch.setattr('builtins.input', lambda _: "Book 1")
    
    # Create library with test setup
    library = Library()
    
    # Manually set books and bypass load/save
    library.books = [
        Book("Book 1", "Author 1"),
        Book("Book 2", "Author 2")
    ]
    original_load = library.load_library
    original_save = library.save_library
    library.load_library = lambda: None
    library.save_library = lambda: None
    
    # Test
    library.delete_book()
    assert len(library.books) == 1
    assert library.books[0].title == "Book 2"
    
    # Restore original methods
    library.load_library = original_load
    library.save_library = original_save