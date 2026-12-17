from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        print("Task title must be text.")
        return False
    if len(title) == 0 or len(title.strip()) == 0:
        print("Task title cannot be empty.")
        return False
    return True
    
def validate_task_description(description):
    if not isinstance(description, str):
        print("Task description must be text.")
        return False
    if len(description) == 0 or len(description.strip()) == 0:
        print("Task description cannot be empty.")
        return False
    return True
    
def validate_due_date(due_date):
    if not isinstance(due_date, str):
        print("Due date must be text in YYYY-MM-DD format.")
        return False

    try:
        parsed_date = datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError as error:
        print(f"Due date must be a valid date in YYYY-MM-DD format: {error}")
        return False

    if parsed_date.strftime("%Y-%m-%d") != due_date:
        print("Due date must use the YYYY-MM-DD format.")
        return False
    return True