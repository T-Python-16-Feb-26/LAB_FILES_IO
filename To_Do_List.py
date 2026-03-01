
while True:
    user_input = input("Do you want to add a new To-Do item? (y/n) or type 'exit' to quit: ").strip().lower()

    if user_input == "exit":
        print("Thank you for using the To-Do program, come back again soon.")
        break

    elif user_input == "y":
        new_item = input("Enter your new To-Do item: ").strip()

        with open("to_do.txt", "a") as file:
            file.write(new_item + "\n")

        print("Item added successfully!\n")

    elif user_input == "n":
        read_choice = input("Do you want to list your To-Do items? (y/n): ").strip().lower()

        if read_choice == "y":
            try:
                with open("to_do.txt", "r") as file:
                    items = file.readlines()

                    if not items:
                        print("Your To-Do list is empty.\n")
                    else:
                        print("\nYour To-Do List:")
                        for item in items:
                            print(item.strip())
                        print()

            except FileNotFoundError:
                print("No To-Do list found yet.\n")

        elif read_choice == "n":
            print("Okay, returning to main menu.\n")

        else:
            print("Invalid input. Please type 'y' or 'n'.\n")

    else:
        print("Invalid input. Please type 'y', 'n', or 'exit'.\n")