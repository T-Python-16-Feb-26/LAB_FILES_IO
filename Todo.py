FILE_NAME = "ToDo.txt"

while True:
    user_input = input("Do you want to add a new To-Do item? answer by 'y' for yes and 'n' for no. or type exit: ").lower().strip()

    if user_input == "y":
        to_do_item = input("Type your new To-Do item: ")
        with open(FILE_NAME, "a") as file:
            file.write(to_do_item + "\n")

    elif user_input == "n":
        read_input = input("Do you want to list your To-Do items? (y/n): ").lower().strip()

        if read_input == "y":
            try:
                with open(FILE_NAME, "r") as file:
                    content = file.read()
                    print("\n--- Your To-Do List ---")
                    if content != "":
                        print(content)
                    else:
                        print("Your list is empty.")
                    print("-----------------------\n")
            except FileNotFoundError:
                print("\nfile not found\n")

    elif user_input =='exit':
        print('thank you to use to do list')
        break
    else:
        print("Invalid input.\n")