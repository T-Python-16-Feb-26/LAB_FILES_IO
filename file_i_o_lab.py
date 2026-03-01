

while True:
    user_input = input('Do you want to add a new To-Do item? (y/n) or type "exit" to quit: ').lower()

    if user_input == "y":

        new_item = input("Type your new To-Do item: ")
        
        file = open("to_do.txt", "a", encoding="utf-8")
        file.write(new_item + "\n")
        file.close()

    elif user_input == "n":

        read_input = input("Do you want to list your To-Do items? (y/n): ").lower()
        if read_input == "y":

            file = open("to_do.txt", "r", encoding="utf-8")
            content = file.read()
            print("\nYour To-Do List:")
            print(content)
            file.close()

    elif user_input == "exit":

        print("thank you for using the To-Do program, come back again soon")
        break 

    else:
        print("Please enter y, n, or exit.")