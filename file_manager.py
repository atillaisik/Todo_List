# file_manager.py

# Handles reading and writing tasks to the tasks.txt file using JSON format.
import json

# Name of the file where tasks are stored
TASKS_FILE = "tasks.txt"

def load_tasks():
    """
    Load tasks from the file as a list of dictionaries.
    If file is missing or empty, return an empty list.
    Handles file not found and JSON decode errors gracefully.
    """
    tasks = []
    try:
        # Open the file and load the list of tasks (as dictionaries)
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)
        print("Tasks loaded successfully.")
    except FileNotFoundError:
        # If the file does not exist, start with an empty list
        print("No task file found. Starting with an empty list.")
    except json.JSONDecodeError:
        # If the file is empty or corrupted, start with an empty list
        print("Task file is empty or corrupted. Starting with an empty list.")
    except Exception as e:
        # Catch any other errors
        print(f"Error while loading tasks: {e}")
    return tasks

def save_tasks(tasks):
    """
    Save tasks to the file as JSON.
    Overwrites the file with the current list of tasks.
    Handles errors gracefully.
    """
    try:
        # Write the list of tasks (as dictionaries) to the file in JSON format
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)
        print("Tasks saved successfully.")
    except Exception as e:
        # Catch any errors during saving
        print(f"Error while saving tasks: {e}")