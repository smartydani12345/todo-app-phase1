"""
Business logic operations for the Todo List Manager application.

This module provides validated operations for task management with
proper error handling and business rules enforcement.
"""

from typing import Optional

from models import MAX_DESCRIPTION_LENGTH, MAX_TITLE_LENGTH, Task
from storage import TaskStorage


def add_task(
    storage: TaskStorage, title: str, description: str = ""
) -> tuple[bool, str, Optional[Task]]:
    """
    Add a new task with validation.

    Args:
        storage: TaskStorage instance
        title: Task title (required, 1-200 characters)
        description: Task description (optional, 0-1000 characters)

    Returns:
        Tuple of (success, message, task):
        - success: True if task added, False if validation failed
        - message: User-friendly success/error message
        - task: Created Task object if successful, None otherwise

    Examples:
        >>> storage = TaskStorage()
        >>> success, msg, task = add_task(storage, "Buy groceries", "Milk and eggs")
        >>> success
        True
        >>> task.id
        1

        >>> success, msg, task = add_task(storage, "", "No title")
        >>> success
        False
        >>> "empty" in msg.lower()
        True
    """
    # Strip whitespace
    title = title.strip()
    description = description.strip()

    # Validate title
    if not title:
        return (False, "✗ Error: Task title cannot be empty.", None)

    if len(title) > MAX_TITLE_LENGTH:
        return (
            False,
            f"✗ Error: Title must be {MAX_TITLE_LENGTH} characters or less.",
            None,
        )

    # Validate description
    if len(description) > MAX_DESCRIPTION_LENGTH:
        return (
            False,
            f"✗ Error: Description must be {MAX_DESCRIPTION_LENGTH} characters or less.",
            None,
        )

    # Create task
    task = storage.create_task(title, description)
    return (True, f"✓ Task #{task.id} added successfully!", task)


def view_all_tasks(storage: TaskStorage) -> tuple[bool, str, list[Task]]:
    """
    Retrieve all tasks from storage.

    Args:
        storage: TaskStorage instance

    Returns:
        Tuple of (success, message, tasks):
        - success: Always True
        - message: Empty string (display handled by UI layer)
        - tasks: List of all Task objects (empty list if none exist)

    Example:
        >>> storage = TaskStorage()
        >>> storage.create_task("Task 1")
        >>> storage.create_task("Task 2")
        >>> success, msg, tasks = view_all_tasks(storage)
        >>> len(tasks)
        2
    """
    tasks = storage.get_all_tasks()
    return (True, "", tasks)


def update_task(
    storage: TaskStorage,
    task_id: int,
    new_title: Optional[str] = None,
    new_description: Optional[str] = None,
) -> tuple[bool, str, Optional[Task]]:
    """
    Update an existing task with validation.

    Args:
        storage: TaskStorage instance
        task_id: ID of task to update
        new_title: New title (None to keep current)
        new_description: New description (None to keep current)

    Returns:
        Tuple of (success, message, task):
        - success: True if updated, False if validation failed or not found
        - message: User-friendly success/error/warning message
        - task: Updated Task object if successful, None otherwise

    Examples:
        >>> storage = TaskStorage()
        >>> task = storage.create_task("Old title", "Old desc")
        >>> success, msg, updated = update_task(storage, 1, new_title="New title")
        >>> success
        True
        >>> updated.title
        'New title'

        >>> success, msg, _ = update_task(storage, 999, new_title="Test")
        >>> success
        False
        >>> "not found" in msg.lower()
        True
    """
    # Check if task exists
    task = storage.get_task(task_id)
    if task is None:
        return (False, f"✗ Error: Task #{task_id} not found.", None)

    # Check if any changes provided
    if new_title is None and new_description is None:
        return (False, "⚠ Warning: No changes were made.", None)

    # Validate new title if provided
    if new_title is not None:
        new_title = new_title.strip()
        if not new_title:
            return (False, "✗ Error: Title cannot be empty.", None)
        if len(new_title) > MAX_TITLE_LENGTH:
            return (
                False,
                f"✗ Error: Title must be {MAX_TITLE_LENGTH} characters or less.",
                None,
            )

    # Validate new description if provided
    if new_description is not None:
        new_description = new_description.strip()
        if len(new_description) > MAX_DESCRIPTION_LENGTH:
            return (
                False,
                f"✗ Error: Description must be {MAX_DESCRIPTION_LENGTH} characters or less.",
                None,
            )

    # Update task
    storage.update_task(task_id, new_title, new_description)
    updated_task = storage.get_task(task_id)
    return (True, f"✓ Task #{task_id} updated successfully!", updated_task)


def delete_task(storage: TaskStorage, task_id: int) -> tuple[bool, str]:
    """
    Delete a task by ID.

    Args:
        storage: TaskStorage instance
        task_id: ID of task to delete

    Returns:
        Tuple of (success, message):
        - success: True if deleted, False if not found
        - message: User-friendly success/error message

    Examples:
        >>> storage = TaskStorage()
        >>> task = storage.create_task("To delete")
        >>> success, msg = delete_task(storage, 1)
        >>> success
        True
        >>> "deleted successfully" in msg.lower()
        True

        >>> success, msg = delete_task(storage, 999)
        >>> success
        False
        >>> "not found" in msg.lower()
        True
    """
    # Check if task exists
    task = storage.get_task(task_id)
    if task is None:
        return (False, f"✗ Error: Task #{task_id} not found.")

    # Delete task
    storage.delete_task(task_id)
    return (True, f"✓ Task #{task_id} deleted successfully!")


def toggle_task_completion(
    storage: TaskStorage, task_id: int
) -> tuple[bool, str, Optional[Task]]:
    """
    Toggle the completion status of a task.

    Args:
        storage: TaskStorage instance
        task_id: ID of task to toggle

    Returns:
        Tuple of (success, message, task):
        - success: True if toggled, False if not found
        - message: User-friendly success/error message with new status
        - task: Updated Task object if successful, None otherwise

    Examples:
        >>> storage = TaskStorage()
        >>> task = storage.create_task("To complete")
        >>> success, msg, toggled = toggle_task_completion(storage, 1)
        >>> success
        True
        >>> toggled.completed
        True
        >>> "complete" in msg.lower()
        True

        >>> success, msg, toggled = toggle_task_completion(storage, 1)
        >>> toggled.completed
        False
        >>> "incomplete" in msg.lower()
        True
    """
    # Check if task exists
    task = storage.get_task(task_id)
    if task is None:
        return (False, f"✗ Error: Task #{task_id} not found.", None)

    # Toggle completion
    storage.toggle_complete(task_id)
    updated_task = storage.get_task(task_id)

    # Generate appropriate message based on new status
    status = "complete" if updated_task.completed else "incomplete"
    message = f"✓ Task #{task_id} marked as {status}!"

    return (True, message, updated_task)
