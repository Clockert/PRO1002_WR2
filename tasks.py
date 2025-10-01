"""
Tasks module for Exercise 2: Task List Manager
Contains functions to add and remove tasks from a list
"""

def add_task(task_list, task):
    """Add a task to the task list"""
    task_list.append(task)
    return task_list

def remove_task(task_list, task):
    """Remove a task from the task list if it exists"""
    if task in task_list:
        task_list.remove(task)
    else:
        print(f"Task '{task}' not found in the list.")
    return task_list
