import json
import os

FILE_NAME = "books.json"


# -------------------------
# Helper Functions
# -------------------------

def load_books():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_books(books):
    with open(FILE_NAME, "w") as file:
        json.dump(books, file, indent=4)


# -------------------------
# Core Functions
# -------------------------

def add_book(title, author):
    books = load_books()

    new_book = {
        "title": title,
        "author": author,
        "status": "available"
    }

    books.append(new_book)
    save_books(books)
    print("Book added successfully!")


def display_books():
    books = load_books()

    if not books:
        print("No books available.")
        return

    for index, book in enumerate(books, start=1):
        print(f"{index}. {book['title']} - {book['author']} ({book['status']})")


def search_book(keyword):
    books = load_books()
    found = False

    for book in books:
        if keyword.lower() in book["title"].lower():
            print(f"{book['title']} - {book['author']} ({book['status']})")
            found = True

    if not found:
        print("No matching book found.")


def delete_book(title):
    books = load_books()
    updated_books = [book for book in books if book["title"].lower() != title.lower()]

    if len(books) == len(updated_books):
        print("Book not found.")
    else:
        save_books(updated_books)
        print("Book deleted successfully!")


def borrow_book(title):
    books = load_books()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "available":
                book["status"] = "borrowed"
                save_books(books)
                print("Book borrowed successfully!")
                return
            else:
                print("Book is already borrowed.")
                return

    print("Book not found.")


def return_book(title):
    books = load_books()

    for book in books:
        if book["title"].lower() == title.lower():
            if book["status"] == "borrowed":
                book["status"] = "available"
                save_books(books)
                print("Book returned successfully!")
                return
            else:
                print("Book was not borrowed.")
                return

    print("Book not found.")