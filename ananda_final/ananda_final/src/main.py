"""
Main module for the library application.
"""
# Import with flexibility for both running and testing
try:
    from library import Library  # For running the app
except ImportError:
    from src.library import Library  # For tests

def main():
    """Main function to run the library application."""
    library = Library()

    while True:
        print("\nLib System")
        print("1. Show Books")
        print("2. Insert Book")
        print("3. Remove Book")
        print("4. Save & Exit")

        choice = input("Choice: ")

        if choice == '1':
            library.show_books()
        elif choice == '2':
            library.add_book()
        elif choice == '3':
            library.delete_book()
        elif choice == '4':
            library.save_library()
            print("Saved. Bye!")
            break
        else:
            print("Wrong. 1-4 only.")

if __name__ == "__main__":
    main()