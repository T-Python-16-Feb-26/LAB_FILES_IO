from library.librarian import *
from library.storage import load_library, save_library

library = load_library()

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        add_book(library, title, author, isbn)
        save_library(library)

    elif choice == "2":
        display_books(library)

    elif choice == "3":
        isbn = input("Enter ISBN: ")
        if isbn in library:
            book = library[isbn]
            status = "Available" if book["available"] else "Checked Out"
            print(f"{book['title']} - {status}")
        else:
            print("Book not found")

    elif choice == "4":
        isbn = input("Enter ISBN to delete: ")
        remove_book(library, isbn)
        save_library(library)

    elif choice == "5":
        isbn = input("Enter ISBN to borrow: ")
        check_out_book(library, isbn)
        save_library(library)

    elif choice == "6":
        isbn = input("Enter ISBN to return: ")
        return_book(library, isbn)
        save_library(library)

    elif choice == "7":
        print("Goodbye")
        break

    else:
        print("Invalid choice")