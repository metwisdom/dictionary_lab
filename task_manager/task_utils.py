# Import validation functions
from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        return False
    if not validate_task_description(description):
        return False
    if not validate_due_date(due_date):
        return False

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < len(tasks):
        print("Invalid task index.")
        return False

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
        return pending_tasks

    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(
                f"{index}. {task['title']} - {task['description']} "
                f"(Due: {task['due_date']})"
            )

    return pending_tasks

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total_tasks = len(tasks)
    completed_tasks = sum(task["completed"] for task in tasks)
    progress = completed_tasks / total_tasks * 100 if total_tasks else 0
    print(f"Progress: {progress:.0f}% ({completed_tasks}/{total_tasks} tasks completed)")
    return progress