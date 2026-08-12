class Book:
    """Represents a single book with a title."""

    def __init__(self, title):
        pass  # delete this line and write your code


class Library:
    """
    Represents a library that holds a list of available Book objects
    and lets you check them out by title.

    checkout(title):
    - If a book with this title is in available_books, remove it from
      the list and return "You checked out {title}"
    - If no book with this title is available, return
      "{title} is not available"

    Example:
    lib = Library()
    lib.add_book(Book("Dune"))
    lib.add_book(Book("1984"))
    lib.checkout("Dune")   -> "You checked out Dune"
    lib.checkout("Dune")   -> "Dune is not available"  (already checked out)
    """

    def __init__(self):
        pass  # delete this line and write your code

    def add_book(self, book):
        pass  # delete this line and write your code

    def checkout(self, title):
        pass  # delete this line and write your code
