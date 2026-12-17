if __package__:
    from .validation import (
        validate_due_date,
        validate_task_description,
        validate_task_title,
    )
else:
    from task_manager.validation import (
        validate_due_date,
        validate_task_description,
        validate_task_title,
    )


tasks = []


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


def mark_task_as_complete(index, tasks=None):
    task_list = globals()["tasks"] if tasks is None else tasks
    if isinstance(index, bool) or not isinstance(index, int) or not 0 <= index < len(task_list):
        print("Invalid task index.")
        return False

    task_list[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=None):
    task_list = globals()["tasks"] if tasks is None else tasks
    pending_tasks = [task for task in task_list if not task["completed"]]
    if not pending_tasks:
        print("No pending tasks.")
        return pending_tasks

    for index, task in enumerate(task_list, start=1):
        if not task["completed"]:
            print(
                f"{index}. {task['title']} - {task['description']} "
                f"(Due: {task['due_date']})"
            )

    return pending_tasks


def calculate_progress(tasks=None):
    task_list = globals()["tasks"] if tasks is None else tasks
    total_tasks = len(task_list)
    completed_tasks = sum(task["completed"] for task in task_list)
    return completed_tasks / total_tasks * 100 if total_tasks else 0.0
