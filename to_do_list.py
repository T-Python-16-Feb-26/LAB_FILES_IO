FILE_NAME = "to_do.txt"

menu = """
Choose from the menu:
1- Start To-Do List Program
2- Exit
"""

menu_yes_no = """
1- Yes
2- No
"""

while True:
    user_input = input(menu).strip()

    if user_input == "2":
        print("thank you for using the To-Do program, come back again soon")
        break

    elif user_input == "1":
        add_choice = input(f"Do you want to add a new To-Do item? {menu_yes_no} ").strip()

        if add_choice == "1":
            task = input("Enter new To-Do item: ").strip()
            if task:
                with open(FILE_NAME, "a", encoding="utf-8") as file:
                    file.write(task + "\n")
                print("To-Do item added successfully.")

        elif add_choice == "2":
            list_choice = input(f"Do you want to list your To-Do items? {menu_yes_no} ").strip()

            if list_choice == "1":
                try:
                    with open(FILE_NAME, "r", encoding="utf-8") as file:
                        tasks = file.readlines()

                    if not tasks:
                        print("Your To-Do list is empty.")
                    else:
                        print("Your To-Do items:")
                        for task in tasks:
                            print(task.strip())

                except FileNotFoundError:
                    print("Your To-Do list is empty.")

    else:
        print("Invalid choice, please try again.")