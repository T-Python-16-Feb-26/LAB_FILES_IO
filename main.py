import json
from library.librarian import (
    add_book,
    remove_book,
    check_out_book,
    return_book,
    display_books
)

FILE_NAME = "library.json"

try:
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        library = json.load(file)
except FileNotFoundError:
    library = {}

MENU = """
Library Menu:
1- Add Book
2- Display All Books
3- Search Book by ISBN
4- Delete Book
5- Borrow (Check Out) Book
6- Return Book
7- Exit
"""

def save_library():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(library, file, indent=4)

def show_books():
    success, books = display_books(library)
    if not success:
        print("Library is empty.")
        return

    for book in books:
        print(book)

def search_book():
    isbn = input("Enter ISBN to search: ").strip()
    if isbn in library:
        book = library[isbn]
        status = "Available" if book["available"] else "Checked Out"
        print(f'{book["title"]} by {book["author"]} (ISBN: {book["isbn"]}) - {status}')
    else:
        print("Book not found.")

while True:
    choice = input(MENU).strip()

    if choice == "1":
        title = input("Enter book title: ").strip()
        author = input("Enter author: ").strip()
        isbn = input("Enter ISBN: ").strip()
        success, message = add_book(library, title, author, isbn)
        print(message)
        if success:
            save_library()

    elif choice == "2":
        show_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        isbn = input("Enter ISBN to delete: ").strip()
        success, message = remove_book(library, isbn)
        print(message)
        if success:
            save_library()

    elif choice == "5":
        isbn = input("Enter ISBN to borrow: ").strip()
        success, message = check_out_book(library, isbn)
        print(message)
        if success:
            save_library()

    elif choice == "6":
        isbn = input("Enter ISBN to return: ").strip()
        success, message = return_book(library, isbn)
        print(message)
        if success:
            save_library()

    elif choice == "7":
        print("Goodbye! Thank you for using the Library system.")
        break

    else:
        print("Invalid choice. Please try again.")