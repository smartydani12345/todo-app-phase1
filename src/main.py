"""
Main application entry point for the Todo List Manager.

This module orchestrates the application flow, menu loop, and command routing.
"""

import sys
import operations
import ui
from storage import TaskStorage

# Set UTF-8 encoding for console output (Windows compatibility)
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())


def handle_add_task(storage: TaskStorage) -> None:
    """
    Handle the Add Task menu option.

    Prompts user for task details, validates, and adds to storage.

    Args:
        storage: TaskStorage instance
    """
    title, description = ui.get_task_input()
    success, message, task = operations.add_task(storage, title, description)
    ui.show_message(message)


def handle_view_tasks(storage: TaskStorage) -> None:
    """
    Handle the View All Tasks menu option.

    Retrieves and displays all tasks with formatting.

    Args:
        storage: TaskStorage instance
    """
    success, message, tasks = operations.view_all_tasks(storage)
    ui.display_all_tasks(tasks)


def handle_update_task(storage: TaskStorage) -> None:
    """
    Handle the Update Task menu option.

    Prompts for task ID and new values, validates, and updates task.

    Args:
        storage: TaskStorage instance
    """
    task_id = ui.get_task_id_input("Enter task ID to update: ")
    if task_id is None:
        return

    # Show current task
    task = storage.get_task(task_id)
    if task is None:
        ui.show_message(f"✗ Error: Task #{task_id} not found.")
        return

    print()
    print("Current task:")
    ui.display_task(task)

    # Get new values
    new_title = input("Enter new title (press Enter to keep current): ").strip()
    new_description = input(
        "Enter new description (press Enter to keep current): "
    ).strip()

    # Convert empty strings to None (keep current)
    if not new_title:
        new_title = None
    if not new_description:
        new_description = None

    # Update task
    success, message, updated_task = operations.update_task(
        storage, task_id, new_title, new_description
    )
    ui.show_message(message)

    # Show updated task on success
    if success and updated_task:
        print("Updated task:")
        ui.display_task(updated_task)


def handle_delete_task(storage: TaskStorage) -> None:
    """
    Handle the Delete Task menu option.

    Prompts for task ID, shows confirmation, and deletes if confirmed.

    Args:
        storage: TaskStorage instance
    """
    task_id = ui.get_task_id_input("Enter task ID to delete: ")
    if task_id is None:
        return

    # Show task to be deleted
    task = storage.get_task(task_id)
    if task is None:
        ui.show_message(f"✗ Error: Task #{task_id} not found.")
        return

    print()
    print("Task to delete:")
    ui.display_task(task)

    # Get confirmation
    confirmed = ui.get_confirmation("Are you sure you want to delete this task? (y/n): ")

    if confirmed:
        success, message = operations.delete_task(storage, task_id)
        ui.show_message(message)
    else:
        ui.show_message("⚠ Deletion cancelled.")


def handle_toggle_completion(storage: TaskStorage) -> None:
    """
    Handle the Mark Task Complete/Incomplete menu option.

    Prompts for task ID, toggles completion status, and displays result.

    Args:
        storage: TaskStorage instance
    """
    task_id = ui.get_task_id_input("Enter task ID to toggle status: ")
    if task_id is None:
        return

    success, message, task = operations.toggle_task_completion(storage, task_id)
    ui.show_message(message)

    # Show updated task on success
    if success and task:
        ui.display_task(task)


def main() -> None:
    """
    Main application loop.

    Initializes storage and runs the interactive menu loop until user exits.
    """
    # Initialize storage
    storage = TaskStorage()

    # Main menu loop
    while True:
        ui.display_menu()
        choice = ui.get_menu_choice()

        if choice == 1:
            handle_add_task(storage)
        elif choice == 2:
            handle_view_tasks(storage)
        elif choice == 3:
            handle_update_task(storage)
        elif choice == 4:
            handle_delete_task(storage)
        elif choice == 5:
            handle_toggle_completion(storage)
        elif choice == 0:
            print("Thank you for using Todo List Manager. Goodbye!")
            break


if __name__ == "__main__":
    main()
