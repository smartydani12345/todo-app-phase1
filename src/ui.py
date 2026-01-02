"""
User interface functions for the Todo List Manager application.

This module provides CLI display and input functions for user interaction.
"""

from typing import Optional

from models import Task


def display_menu() -> None:
    """
    Display the main menu with all available options.

    Shows formatted menu with header, options 1-5, and exit option 0.
    """
    print()
    print("=" * 40)
    print("        TODO LIST MANAGER")
    print("=" * 40)
    print()
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("0. Exit")
    print()


def get_menu_choice() -> int:
    """
    Get and validate user menu selection.

    Prompts user for choice and validates it's an integer between 0-5.
    Re-prompts on invalid input.

    Returns:
        Valid menu choice (0-5)

    Example:
        >>> # User enters "1"
        >>> choice = get_menu_choice()
        >>> choice
        1
    """
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 0 <= choice <= 5:
                return choice
            else:
                print("✗ Invalid choice. Please enter 0-5.")
        except ValueError:
            print("✗ Invalid choice. Please enter 0-5.")


def display_task(task: Task) -> None:
    """
    Display a single task with formatting.

    Shows task ID, status indicator (✓/✗), title, and description.

    Args:
        task: Task object to display

    Example:
        >>> task = Task(id=1, title="Test", description="Desc", completed=False)
        >>> display_task(task)
        [1] ✗ Test
            Desc
    """
    status = "✓" if task.completed else "✗"
    print(f"[{task.id}] {status} {task.title}")
    if task.description:
        print(f"    {task.description}")
    else:
        print("    (No description)")
    print()


def display_all_tasks(tasks: list[Task]) -> None:
    """
    Display all tasks with summary statistics.

    Shows header, all tasks formatted, and summary with counts.

    Args:
        tasks: List of Task objects to display

    Example:
        >>> tasks = [Task(1, "Task 1", "", True), Task(2, "Task 2", "", False)]
        >>> display_all_tasks(tasks)
        === All Tasks ===
        ...
        Total: 2 tasks (1 completed, 1 pending)
    """
    print()
    print("=== All Tasks ===")
    print()

    if not tasks:
        print("No tasks found. Add your first task!")
        print()
        return

    for task in tasks:
        display_task(task)

    # Calculate statistics
    completed_count = sum(1 for task in tasks if task.completed)
    pending_count = len(tasks) - completed_count

    print(f"Total: {len(tasks)} tasks ({completed_count} completed, {pending_count} pending)")
    print()


def get_task_input() -> tuple[str, str]:
    """
    Prompt user for task title and description.

    Returns:
        Tuple of (title, description) as entered by user

    Example:
        >>> # User enters "Buy milk" and "From the store"
        >>> title, desc = get_task_input()
        >>> title
        'Buy milk'
        >>> desc
        'From the store'
    """
    title = input("Enter task title: ")
    description = input("Enter task description (optional, press Enter to skip): ")
    return (title, description)


def get_task_id_input(prompt: str = "Enter task ID: ") -> Optional[int]:
    """
    Get and validate task ID from user.

    Args:
        prompt: Prompt message to display

    Returns:
        Task ID as integer if valid, None if invalid

    Example:
        >>> # User enters "1"
        >>> task_id = get_task_id_input()
        >>> task_id
        1

        >>> # User enters "abc"
        >>> task_id = get_task_id_input()
        ✗ Error: Invalid task ID. Please enter a number.
        >>> task_id
        None
    """
    try:
        task_id = int(input(prompt))
        return task_id
    except ValueError:
        print("✗ Error: Invalid task ID. Please enter a number.")
        return None


def get_confirmation(prompt: str) -> bool:
    """
    Get yes/no confirmation from user.

    Args:
        prompt: Question to ask user (should include instructions)

    Returns:
        True for yes, False for no

    Example:
        >>> # User enters "y"
        >>> confirmed = get_confirmation("Are you sure? (y/n): ")
        >>> confirmed
        True

        >>> # User enters "N"
        >>> confirmed = get_confirmation("Are you sure? (y/n): ")
        >>> confirmed
        False
    """
    while True:
        response = input(prompt).strip().lower()
        if response in ("y", "yes"):
            return True
        elif response in ("n", "no"):
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")


def show_message(message: str) -> None:
    """
    Display a message to the user with spacing.

    Args:
        message: Message to display

    Example:
        >>> show_message("✓ Task added successfully!")
        ✓ Task added successfully!

    """
    print(message)
    print()
