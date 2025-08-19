from colorama import Fore, Style, init
# Initialize colorama for colored terminal output
init(autoreset=True)
# Show overdue tasks

# For date handling (overdue tasks, etc.)
from datetime import datetime

def show_overdue_tasks(tasks):
    """
    Print tasks whose due date is before today and not completed.
    Only tasks with a valid due date and not marked as done are shown.
    """
    today = datetime.today().date()
    overdue = []
    for t in tasks:
        due = t.get("due_date", "-")
        if due and due != "-":
            try:
                due_date = datetime.strptime(due, "%Y-%m-%d").date()
                if due_date < today and not t.get("done", False):
                    overdue.append(t)
            except ValueError:
                continue
    if not overdue:
        print("No overdue tasks!")
        return
    print("--- OVERDUE TASKS ---")
    for idx, task in enumerate(overdue, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        priority = task.get("priority", "Medium")
        if priority == "High":
            priority_color = Fore.RED
        elif priority == "Low":
            priority_color = Fore.CYAN
        else:
            priority_color = Fore.WHITE
        due_date = task.get("due_date", "-")
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL}, Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
    print("----------------------")
# Filter tasks by due date
    """
    Print tasks that match the given due date (YYYY-MM-DD).
    Shows priority and completion status.
    """
    filtered = [t for t in tasks if t.get("due_date", "-") == due_date]
    if not filtered:
        print(f"No tasks found with due date: {due_date}")
        return
    print(f"--- TASKS WITH DUE DATE: {due_date} ---")
    for idx, task in enumerate(filtered, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        priority = task.get("priority", "Medium")
        if priority == "High":
            priority_color = Fore.RED
        elif priority == "Low":
            priority_color = Fore.CYAN
        else:
            priority_color = Fore.WHITE
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL})")
    print("-----------------------------------")
# tasks.py

    """
    Print the list of all tasks with their completion status, priority, and due date.
    Uses colored output for readability.
    """
    if not tasks:
        print("No tasks found.")
    else:
        print("--- TASK LIST ---")
        for idx, task in enumerate(tasks, 1):
            status = "[X]" if task.get("done", False) else "[ ]"
            status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
            priority = task.get("priority", "Medium")
            if priority == "High":
                priority_color = Fore.RED
            elif priority == "Low":
                priority_color = Fore.CYAN
            else:
                priority_color = Fore.WHITE
            due_date = task.get("due_date", "-")
            print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL}, Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
        print("-----------------")

    """
    Add a new task to the list.
    Prompts for priority and due date.
    Returns True if added, False otherwise.
    """
    if new_task.strip() == "":
        print("Cannot add an empty task!")
        return False
    priority = input("Enter priority (High/Medium/Low, default is Medium): ").capitalize()
    if priority not in ["High", "Medium", "Low"]:
        priority = "Medium"
    due_date = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()
    if due_date == "":
        due_date = "-"
    tasks.append({"text": new_task.strip(), "done": False, "priority": priority, "due_date": due_date})
    print(f"Task '{new_task.strip()}' added with priority {priority} and due date {due_date}.")
    return True

    """
    Edit a task by its number.
    Allows changing the text, priority, and due date.
    Returns True if successful, False otherwise.
    """
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    if new_text.strip() == "":
        print("Task cannot be empty!")
        return False
    old_text = tasks[task_number - 1]["text"]
    tasks[task_number - 1]["text"] = new_text.strip()
    old_priority = tasks[task_number - 1].get("priority", "Medium")
    new_priority = input(f"Enter new priority for task {task_number} (High/Medium/Low, current: {old_priority}): ").capitalize()
    if new_priority not in ["High", "Medium", "Low"]:
        new_priority = old_priority
    tasks[task_number - 1]["priority"] = new_priority
    old_due = tasks[task_number - 1].get("due_date", "-")
    new_due = input(f"Enter new due date for task {task_number} (YYYY-MM-DD, current: {old_due}): ").strip()
    if new_due == "":
        new_due = old_due
    tasks[task_number - 1]["due_date"] = new_due
    print(f"Task updated: '{old_text}' -> '{new_text.strip()}', Priority: {old_priority} -> {new_priority}, Due: {old_due} -> {new_due}")
    return True

    """
    Delete a task by its number.
    Returns True if successful, False otherwise.
    """
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    removed = tasks.pop(task_number - 1)
    print(f"Task '{removed['text']}' deleted.")
    return True

    """
    Toggle the completion status of a task by its number.
    Marks as completed or not completed.
    Returns True if successful, False otherwise.
    """
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    tasks[task_number - 1]["done"] = not tasks[task_number - 1]["done"]
    status = "completed" if tasks[task_number - 1]["done"] else "not completed"
    print(f"Task '{tasks[task_number - 1]['text']}' marked as {status}.")
    return True

    """
    Print the list of tasks sorted by priority (High > Medium > Low), showing due date.
    Uses colored output for readability.
    """
    if not tasks:
        print("No tasks found.")
        return
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    sorted_tasks = sorted(tasks, key=lambda t: priority_order.get(t.get("priority", "Medium"), 1))
    print("--- TASK LIST (Sorted by Priority) ---")
    for idx, task in enumerate(sorted_tasks, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        priority = task.get("priority", "Medium")
        if priority == "High":
            priority_color = Fore.RED
        elif priority == "Low":
            priority_color = Fore.CYAN
        else:
            priority_color = Fore.WHITE
        due_date = task.get("due_date", "-")
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL}, Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
    print("-------------------------------------")

    """
    Print tasks that match the given priority (High, Medium, or Low), showing due date.
    Uses colored output for readability.
    """
    filtered = [t for t in tasks if t.get("priority", "Medium") == priority]
    if not filtered:
        print(f"No tasks found with priority: {priority}")
        return
    print(f"--- TASKS WITH PRIORITY: {priority} ---")
    for idx, task in enumerate(filtered, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        due_date = task.get("due_date", "-")
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
    print("-----------------------------------")
# tasks.py

def list_tasks(tasks):
    """Print the list of tasks with their completion status."""
    if not tasks:
        print("No tasks found.")
    else:
        print("--- TASK LIST ---")
        for idx, task in enumerate(tasks, 1):
            status = "[X]" if task.get("done", False) else "[ ]"
            priority = task.get("priority", "Medium")
            print(f"{idx}. {status} {task['text']} (Priority: {priority})")
        print("-----------------")

def add_task(tasks, new_task):
    """Add a new task if it is not empty. Returns True if added, False otherwise."""
    if new_task.strip() == "":
        print("Cannot add an empty task!")
        return False
    # Ask for priority
    priority = input("Enter priority (High/Medium/Low, default is Medium): ").capitalize()
    if priority not in ["High", "Medium", "Low"]:
        priority = "Medium"
    due_date = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()
    if due_date == "":
        due_date = "-"
    tasks.append({"text": new_task.strip(), "done": False, "priority": priority, "due_date": due_date})
    print(f"Task '{new_task.strip()}' added with priority {priority} and due date {due_date}.")
    return True

def edit_task(tasks, task_number, new_text):
    """Edit a task by its number. Returns True if successful, False otherwise."""
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    if new_text.strip() == "":
        print("Task cannot be empty!")
        return False
    old_text = tasks[task_number - 1]["text"]
    tasks[task_number - 1]["text"] = new_text.strip()
    # Edit priority
    old_priority = tasks[task_number - 1].get("priority", "Medium")
    new_priority = input(f"Enter new priority for task {task_number} (High/Medium/Low, current: {old_priority}): ").capitalize()
    if new_priority not in ["High", "Medium", "Low"]:
        new_priority = old_priority
    tasks[task_number - 1]["priority"] = new_priority
    # Edit due date
    old_due = tasks[task_number - 1].get("due_date", "-")
    new_due = input(f"Enter new due date for task {task_number} (YYYY-MM-DD, current: {old_due}): ").strip()
    if new_due == "":
        new_due = old_due
    tasks[task_number - 1]["due_date"] = new_due
    print(f"Task updated: '{old_text}' -> '{new_text.strip()}', Priority: {old_priority} -> {new_priority}, Due: {old_due} -> {new_due}")
    return True

def delete_task(tasks, task_number):
    """Delete a task by its number. Returns True if successful, False otherwise."""
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    removed = tasks.pop(task_number - 1)
    print(f"Task '{removed['text']}' deleted.")
    return True

def toggle_task_done(tasks, task_number):
    """Toggle the completion status of a task by its number."""
    if not (1 <= task_number <= len(tasks)):
        print("Invalid task number!")
        return False
    tasks[task_number - 1]["done"] = not tasks[task_number - 1]["done"]
    status = "completed" if tasks[task_number - 1]["done"] else "not completed"
    print(f"Task '{tasks[task_number - 1]['text']}' marked as {status}.")
    return True

# --- Advanced Task Listing and Filtering Functions ---
def list_tasks_by_priority(tasks):
    """
    Print the list of tasks sorted by priority (High > Medium > Low), showing due date.
    Uses colored output for readability.
    """
    if not tasks:
        print("No tasks found.")
        return
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    sorted_tasks = sorted(tasks, key=lambda t: priority_order.get(t.get("priority", "Medium"), 1))
    print("--- TASK LIST (Sorted by Priority) ---")
    for idx, task in enumerate(sorted_tasks, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        priority = task.get("priority", "Medium")
        if priority == "High":
            priority_color = Fore.RED
        elif priority == "Low":
            priority_color = Fore.CYAN
        else:
            priority_color = Fore.WHITE
        due_date = task.get("due_date", "-")
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL}, Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
    print("-------------------------------------")

def filter_tasks_by_priority(tasks, priority):
    """
    Print tasks that match the given priority (High, Medium, or Low), showing due date.
    Uses colored output for readability.
    """
    filtered = [t for t in tasks if t.get("priority", "Medium") == priority]
    if not filtered:
        print(f"No tasks found with priority: {priority}")
        return
    print(f"--- TASKS WITH PRIORITY: {priority} ---")
    for idx, task in enumerate(filtered, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        due_date = task.get("due_date", "-")
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Due: {Fore.MAGENTA}{due_date}{Style.RESET_ALL})")
    print("-----------------------------------")

def filter_tasks_by_due_date(tasks, due_date):
    """
    Print tasks that match the given due date (YYYY-MM-DD).
    Shows priority and completion status.
    """
    filtered = [t for t in tasks if t.get("due_date", "-") == due_date]
    if not filtered:
        print(f"No tasks found with due date: {due_date}")
        return
    print(f"--- TASKS WITH DUE DATE: {due_date} ---")
    for idx, task in enumerate(filtered, 1):
        status = "[X]" if task.get("done", False) else "[ ]"
        status_color = Fore.GREEN if task.get("done", False) else Fore.YELLOW
        priority = task.get("priority", "Medium")
        if priority == "High":
            priority_color = Fore.RED
        elif priority == "Low":
            priority_color = Fore.CYAN
        else:
            priority_color = Fore.WHITE
        print(f"{idx}. {status_color}{status}{Style.RESET_ALL} {task['text']} (Priority: {priority_color}{priority}{Style.RESET_ALL})")
    print("-----------------------------------")
