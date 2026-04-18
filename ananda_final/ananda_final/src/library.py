"""
Library module that handles book operations.
"""
# Import with flexibility for both running and testing
try:
    from data_manager import load_data, save_data  # For running the app
except ImportError:
    from src.data_manager import load_data, save_data  # For tests

class Book:
    """A simple book class."""
    
    def __init__(self, title, author):
        """Initialize a book with title and author."""
        self.title = title
        self.author = author
        
    def to_dict(self):
        """Convert book to dictionary."""
        return {'title': self.title, 'author': self.author}


class BookFactory:
    """Factory for creating books."""
    
    @staticmethod
    def create_book(title, author):
        """Create a new book."""
        return Book(title, author)


class Library:
    """Main library class that manages books."""
    
    def __init__(self):
        """Initialize the library."""
        self.books = []
        self.load_library()
        
    def load_library(self):
        """Load books from data file."""
        book_dicts = load_data()
        self.books = []
        for book_dict in book_dicts:
            book = BookFactory.create_book(book_dict['title'], book_dict['author'])
            self.books.append(book)
            
    def save_library(self):
        """Save books to data file."""
        book_dicts = [book.to_dict() for book in self.books]
        save_data(book_dicts)
        
    def show_books(self):
        """Display all books in the library."""
        if not self.books:
            print("Library empty.")
        else:
            for book in self.books:
                print(f"Title: {book.title}, Writer: {book.author}")
                
    def add_book(self):
        """Add a new book to the library."""
        title = input("Book title: ")
        author = input("Writer name: ")
        book = BookFactory.create_book(title, author)
        self.books.append(book)
        print("Book added.")
        
    def delete_book(self):
        """Remove a book from the library."""
        title = input("Book title to remove: ")
        self.books = [book for book in self.books if book.title != title]
        print("Book removed.")