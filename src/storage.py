"""
In-memory storage manager for the Todo List Manager application.

This module provides the TaskStorage class for managing tasks in memory.
"""

from typing import Optional

from models import Task


class TaskStorage:
    """
    Manages in-memory storage of tasks using a dictionary.

    Tasks are stored with their ID as the key for O(1) lookup performance.
    IDs are auto-incremented and never reused during application lifetime.
    """

    def __init__(self) -> None:
        """Initialize empty task storage with ID counter starting at 1."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task with auto-generated ID.

        Args:
            title: Task title (required)
            description: Task description (optional, defaults to empty string)

        Returns:
            The newly created Task object

        Example:
            >>> storage = TaskStorage()
            >>> task = storage.create_task("Buy groceries", "Milk, eggs, bread")
            >>> task.id
            1
        """
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            The Task object if found, None otherwise

        Example:
            >>> storage = TaskStorage()
            >>> task = storage.create_task("Test task")
            >>> storage.get_task(1)
            Task(id=1, title='Test task', description='', completed=False)
            >>> storage.get_task(999)
            None
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks sorted by ID.

        Returns:
            List of all tasks in ascending ID order (empty list if no tasks)

        Example:
            >>> storage = TaskStorage()
            >>> storage.create_task("Task 1")
            >>> storage.create_task("Task 2")
            >>> tasks = storage.get_all_tasks()
            >>> len(tasks)
            2
            >>> [t.id for t in tasks]
            [1, 2]
        """
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def update_task(
        self,
        task_id: int,
        new_title: Optional[str] = None,
        new_description: Optional[str] = None,
    ) -> bool:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: The unique task identifier
            new_title: New title (None to keep current)
            new_description: New description (None to keep current)

        Returns:
            True if task was found and updated, False if task not found

        Example:
            >>> storage = TaskStorage()
            >>> task = storage.create_task("Old title", "Old desc")
            >>> storage.update_task(1, new_title="New title")
            True
            >>> storage.get_task(1).title
            'New title'
            >>> storage.update_task(999, new_title="Test")
            False
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        if new_title is not None:
            task.title = new_title

        if new_description is not None:
            task.description = new_description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task existed and was deleted, False if task not found

        Example:
            >>> storage = TaskStorage()
            >>> task = storage.create_task("To delete")
            >>> storage.delete_task(1)
            True
            >>> storage.delete_task(1)
            False
            >>> storage.get_task(1)
            None
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task was found and toggled, False if task not found

        Example:
            >>> storage = TaskStorage()
            >>> task = storage.create_task("Toggle me")
            >>> task.completed
            False
            >>> storage.toggle_complete(1)
            True
            >>> storage.get_task(1).completed
            True
            >>> storage.toggle_complete(1)
            True
            >>> storage.get_task(1).completed
            False
            >>> storage.toggle_complete(999)
            False
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True
