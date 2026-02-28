from library import librarian


def menu():
    while True:
        print("\n===== Library Menu =====")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Exit")

        choice = input("Choose an option (1-7): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            librarian.add_book(title, author)

        elif choice == "2":
            librarian.display_books()

        elif choice == "3":
            keyword = input("Enter title keyword: ")
            librarian.search_book(keyword)

        elif choice == "4":
            title = input("Enter book title to delete: ")
            librarian.delete_book(title)

        elif choice == "5":
            title = input("Enter book title to borrow: ")
            librarian.borrow_book(title)

        elif choice == "6":
            title = input("Enter book title to return: ")
            librarian.return_book(title)

        elif choice == "7":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()