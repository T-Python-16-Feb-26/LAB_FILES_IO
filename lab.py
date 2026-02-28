def add_item():
    """Adds to do item in to_do.txt. each in a line"""
    file = open("to_do.txt", "a")
    print("Type new To-Do item:")
    user_input = input("- ")
    file.write(user_input + "\n")
    file.close()

def display_items():
    """Displays to do items each in a line. if it exist"""
    print("-"*15)
    print("TO DO LIST:")
    try:
        file = open("to_do.txt", "r")
        for line in file.readlines():
            print("- " + line,end="")
        file.close()
    except FileNotFoundError:
        print("No To-Do items found.")
    print("-"*15)

def invalid_input():
    """Print invalid input and how to correct it."""
    print("*** invalid input. please type (y) for yes (n) for no ***")

def menu():
    """User menu"""
    while True:
        user_input = input("Do you want to add a new To-Do item? (y) for yes (n) for no\nor (exit) to exit. \n- ")
        if user_input == "y":
            add_item()
        elif user_input == "n":
            user_input = input("    Do you want to list your To-Do items? (y) for yes (n) for no\n  - ")
            if user_input == "y":
                display_items()
            elif user_input == "n":
                continue
            else:
                invalid_input()
        elif user_input == "exit":
            break
        else:
            invalid_input()

def main():
    menu()
    print("Thank you for using the To-Do program, come back again soon!")

if __name__ == "__main__":
    main()