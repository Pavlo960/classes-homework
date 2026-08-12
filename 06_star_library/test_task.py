from task import Book, Library


def run_tests():
    lib = Library()
    lib.add_book(Book("Dune"))
    lib.add_book(Book("1984"))

    result = lib.checkout("Dune")
    assert result == "You checked out Dune"
    assert len(lib.available_books) == 1

    result2 = lib.checkout("Dune")
    assert result2 == "Dune is not available"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
