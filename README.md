# To-Do List App (Python, Terminal)


A simple, modular, and well-commented command-line To-Do List application written in Python. Features include task management (add, edit, delete, complete), priorities, due dates, filtering, sorting, overdue detection, and colored terminal output.

## Features
- Add, edit, delete, and complete tasks
- Set task priority (High, Medium, Low)
- Set due dates for tasks
- List tasks, filter by priority or due date
- Sort tasks by priority
- Show overdue tasks
- Colored output for better readability
- Persistent storage using JSON (in `tasks.txt`)

## Installation
1. **Python 3 required** (tested on Python 3.8+)
2. Install dependencies:
   ```sh
   pip install colorama
   ```

## Usage
1. Run the app:
   ```sh
   python main.py
   ```
2. Follow the on-screen menu to manage your tasks.

## How it works
When you run the app, you will see a clear menu in your terminal. You can:
- Add a new task with a description, priority, and optional due date
- List all tasks, with colored output for status and priority
- Edit or delete any task by its number
- Mark tasks as completed or not completed
- Filter tasks by priority or due date
- View tasks sorted by priority
- See overdue tasks (tasks with a due date before today and not completed)
All your tasks are saved automatically in `tasks.txt` (in JSON format), so your data is persistent between runs.

## File Structure
- `main.py` — Main menu and user interface logic
- `tasks.py` — All task management functions (add, edit, delete, complete, filter, sort, etc.)
- `file_manager.py` — Handles reading/writing tasks to `tasks.txt` using JSON
- `tasks.txt` — Stores your tasks (do not edit manually)

## Example Session
```
--- TASK LIST ---
1. [ ] Buy groceries (Priority: High, Due: 2025-08-20)
2. [X] Finish project report (Priority: Medium, Due: 2025-08-18)
-----------------
```
*Created with using Python and colorama.*
