FILE_NAME = "to_do.txt"

while True:
    answer = input("Do you want to add a new To-Do item? (y/n) or type exit: ").lower()

    if answer == "exit":
        print("thank you for using the To-Do program, come back again soon")
        break

    if answer == "y":
        item = input("Enter your new To-Do item: ")
        with open(FILE_NAME, "a") as file:
            file.write(item + "\n")

    elif answer == "n":
        read_answer = input("Do you want to list your To-Do items? (y/n): ").lower()

        if read_answer == "y":
            try:
                with open(FILE_NAME, "r") as file:
                    print("\nYour To-Do List:")
                    for line in file:
                        print(line.strip())
                    print()
            except FileNotFoundError:
                print("No To-Do items found.\n")

    else:
        print("Invalid input.\n")