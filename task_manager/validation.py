from datetime import datetime

def validate_task_title(title):
    
    if not title or not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    
    if not description or not description.strip():
        print("Error: Task description cannot be empty.")
        return False
    return True

def validate_due_date(due_date):
    
    if not due_date or not due_date.strip():
        print("Error: Due date cannot be empty.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Invalid due date format. Please use YYYY-MM-DD.")
        return False