# To-Do List Program

while True:
    user_input = input("Do you want to add a new To-Do item? (y/n) or type 'exit' to quit: ")

    if user_input == "exit":
        print("thank you for using the To-Do program, come back again soon")
        break

    if user_input == "y":
        new_item = input("Type your new To-Do item: ")
        with open("to_do.txt", "a") as file:
            file.write(new_item + "\n")
        print("Item added!\n")

    elif user_input == "n":
        list_choice = input("Do you want to list your To-Do items? (y/n): ")

        if list_choice == "y":
            print("\nYour To-Do List:")
            try:
                with open("to_do.txt", "r") as file:
                    items = file.readlines()
                    for item in items:
                        print("- " + item.strip())
            except FileNotFoundError:
                print("No To-Do items found yet.")
            print()

        elif list_choice == "n":
            print("Okay, returning to main menu...\n")

        else:
            print("Invalid input, try again.\n")

    else:
        print("Invalid input, try again.\n")
