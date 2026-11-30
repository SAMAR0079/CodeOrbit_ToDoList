def my_todo():
    # Create an empty list to store tasks
    tasks = []

    # Run the program continuously
    while True:
        try:
            # Display the menu
            print("\n===== MY TO-DO LIST =====")
            print("1. Add Task. \n2. View Tasks. \n3. Remove Task")

            # Take choice from the user
            option = input("Enter your choice: ")

            # Add a new task
            if option == "1":
                new_task = input("Enter a task: ")

                # Add task to the list
                tasks.append(new_task)
                print("Task added successfully!")

            # View all tasks
            elif option == "2":

                # Check if the list is not empty
                if len(tasks) > 0:

                    # Display tasks with numbers
                    for number, item in enumerate(tasks, start=1):
                        print(f"{number}. {item}")
                else:
                    print("Your task list is empty!")

            # Remove a task
            elif option == "3":

                # Display total number of tasks
                print(f"Total tasks: {len(tasks)}")

                # Check if the list is empty
                if len(tasks) == 0:
                    print("The List is empty!!")

                else:
                    # Ask which task the user wants to delete
                    task_no = int(input("Enter task number to delete: "))

                    # Check if the entered number is valid
                    if 1 <= task_no <= len(tasks):

                        # Convert number into list index
                        task_no -= 1

                        # Remove the selected task
                        tasks.pop(task_no)
                        print("Task deleted successfully!")

                    else:
                        print("Invalid task number!")

            # If user enters an invalid menu choice
            else:
                print("Invalid menu choice!")

        # Handle invalid number input
        except ValueError:
            print("Please enter a valid number!")

        # Ask the user whether to continue
        answer = input("\nDo you want to continue? (yes/no): ").lower()

        # Exit the program
        if answer == "no":
            print("Exiting...")
            break

        # Continue the program
        elif answer != "yes":
            print("Invalid choice!")

            # Ask again
            retry = input("Do you want to continue? (yes/no): ").lower()

            if retry == "yes":
                continue
            else:
                print("Exiting...")
                break


# Call the function to start the program
my_todo()