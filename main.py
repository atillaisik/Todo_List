
# main.py
# Main entry point for the To-Do List application.


# Import task management and file I/O functions
from tasks import list_tasks, add_task, edit_task, delete_task
from file_manager import load_tasks, save_tasks

def show_menu():
    # Display the main menu options
    print("\n--- TO-DO LIST APPLICATION ---")
    print("1. List Tasks")  # Show all tasks
    print("2. Add Task")  # Add a new task
    print("3. Edit Task")  # Edit an existing task
    print("4. Delete Task")  # Delete a task
    print("5. Mark Task as Completed/Not Completed")  # Toggle completion
    print("6. List Tasks Sorted by Priority")  # Show tasks sorted by priority
    print("7. Filter Tasks by Priority")  # Show only tasks with a specific priority
    print("8. Filter Tasks by Due Date")  # Show only tasks with a specific due date
    print("9. Show Overdue Tasks")  # Show tasks past their due date
    print("10. Exit")  # Exit the program


def main():
    # Load existing tasks from file
    tasks = load_tasks()

    # Import additional task functions (for toggling, sorting, filtering, etc.)
    from tasks import toggle_task_done, list_tasks_by_priority, filter_tasks_by_priority, filter_tasks_by_due_date, show_overdue_tasks

    while True:
        show_menu()  # Show menu options
        choice = input("Enter your choice (1-10): ")  # Get user selection

        # List all tasks
        if choice == "1":
            list_tasks(tasks)

        # Add a new task
        elif choice == "2":
            new_task = input("Enter the new task: ")
            if add_task(tasks, new_task):
                save_tasks(tasks)  # Save after adding

        # Edit an existing task
        elif choice == "3":
            list_tasks(tasks)
            try:
                task_num = int(input("Enter the task number to edit: "))
                if 1 <= task_num <= len(tasks):
                    new_text = input(f"Enter new text for task {task_num} ({tasks[task_num-1]['text']}): ")
                    if edit_task(tasks, task_num, new_text):
                        save_tasks(tasks)  # Save after editing
                else:
                    print("Invalid task number!")
            except ValueError:
                print("Please enter a valid number!")

        # Delete a task
        elif choice == "4":
            list_tasks(tasks)
            try:
                task_num = int(input("Enter the task number to delete: "))
                if delete_task(tasks, task_num):
                    save_tasks(tasks)  # Save after deleting
            except ValueError:
                print("Please enter a valid number!")

        # Mark a task as completed or not completed
        elif choice == "5":
            list_tasks(tasks)
            try:
                task_num = int(input("Enter the task number to mark as completed/not completed: "))
                if toggle_task_done(tasks, task_num):
                    save_tasks(tasks)  # Save after toggling
            except ValueError:
                print("Please enter a valid number!")

        # List tasks sorted by priority
        elif choice == "6":
            list_tasks_by_priority(tasks)

        # Filter tasks by priority
        elif choice == "7":
            priority = input("Enter priority to filter by (High/Medium/Low): ").capitalize()
            if priority in ["High", "Medium", "Low"]:
                filter_tasks_by_priority(tasks, priority)
            else:
                print("Invalid priority!")

        # Filter tasks by due date
        elif choice == "8":
            due_date = input("Enter due date to filter by (YYYY-MM-DD): ").strip()
            filter_tasks_by_due_date(tasks, due_date)

        # Show overdue tasks
        elif choice == "9":
            show_overdue_tasks(tasks)

        # Exit the program
        elif choice == "10":
            print("Exiting program... Goodbye!")
            save_tasks(tasks)
            break

        # Handle invalid menu choices
        else:
            print("Invalid choice! Please enter a number between 1 and 10.")

if __name__ == "__main__":
    main()