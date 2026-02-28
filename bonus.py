import sys
sys.path.append("..") # to get to see LAB_MODULES_PACKAGES inside parent directory
from LAB_MODULES_PACKAGES.library import librarian
import json

def search_book(library_data, search_by):
    """Searches libarary for book either by title, author, isbn. prints result of searching."""
    looking_for = input(f"What\'s the {search_by}: ")
    print("Searching...")
    print("Result:-")
    not_found = True
    for book in library_data.values():
        if book[search_by] == looking_for:
            title = book["title"]
            author = book["author"]
            isbn = book["isbn"]
            available = "Available" if book["available"] else "Checked Out"
            print(f"{title} by {author} (ISBN: {isbn}) - {available}")
            not_found = False
    if not_found:
        print(f"Book with {search_by}: {looking_for} is not found")

def get_isbn():
    """Take ISBN from user."""
    return input("Type ISBN: ")

def print_msg():
    """prints menu message."""
    print("-" * 15)
    print("Options:-")
    print("1. Add a book")
    print("2. Display all books")
    print("3. Search for books.")
    print("4. Delete a book")
    print("5. Check out book")
    print("6. Return book")
    print("7. Exit")
    print("-" * 15)

def menu(library_data):
    """Menu for user control."""
    print("Welcome to the library mangement system!")
    while True:
        print_msg()
        user_input = input("- ")
        print()
        match user_input:
            case "1":
                title = input("Book Title: ")
                author = input("Book Author: ")
                isbn = input("Book isbn: ")
                librarian.add_book(library_data, title, author, isbn)
            case "2":
                librarian.display_books(library_data)
            case "3":
                user_input = input("Search by Title (1), Author (2), ISBN (3).\n- ")
                match user_input:
                    case "1":
                        search_by = "title"
                        search_book(library_data, search_by)
                    case "2":
                        search_by = "author"
                        search_book(library_data, search_by)
                    case "3":
                        search_by = "isbn"
                        search_book(library_data, search_by)
                    case _:
                        print("*** Invalid input. Expected 1-3 ***")
            case "4":
                isbn = get_isbn()
                librarian.remove_book(library_data, isbn)
            case "5":
                isbn = get_isbn()
                librarian.check_out_book(library_data, isbn)
            case "6":
                isbn = get_isbn()
                librarian.return_book(library_data, isbn)
            case "7":
                break
            case _:
                print("*** Invalid input. Choose 1-7 from the menu. ***")

def open_j_file():
    """Opening json file. if does not exits creates one."""
    library_data = {}
    try:
        with open('library.json', 'r') as file:
            library_data = json.load(file)
    except FileNotFoundError:
        print("Error: The file 'library.json' was not found. Created new file.")
        with open("library.json", "w") as file:
            json.dump({}, file)
    finally:
        return library_data

def close_j_file(library_data):
    """Writes all changes into the json file by writing everything from skratch."""
    with open('library.json', 'w') as file:
        json.dump(library_data, file, indent=4)
def main():
    """well its main"""
    library_data = open_j_file()
    menu(library_data)
    close_j_file(library_data)

if __name__ == "__main__":
    main()