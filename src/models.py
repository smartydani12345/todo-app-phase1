"""
Data models for the Todo List Manager application.

This module defines the Task entity and validation constants.
"""

from dataclasses import dataclass


# Validation constants
MAX_TITLE_LENGTH: int = 200
MAX_DESCRIPTION_LENGTH: int = 1000


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique task identifier (auto-generated)
        title: Task title (required, 1-200 characters)
        description: Task description (optional, 0-1000 characters)
        completed: Completion status (default: False)
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task data after initialization."""
        if not isinstance(self.id, int) or self.id < 1:
            raise ValueError(f"Task ID must be a positive integer, got: {self.id}")

        if not isinstance(self.title, str):
            raise TypeError(f"Task title must be a string, got: {type(self.title)}")

        if not isinstance(self.description, str):
            raise TypeError(
                f"Task description must be a string, got: {type(self.description)}"
            )

        if not isinstance(self.completed, bool):
            raise TypeError(
                f"Task completed must be a boolean, got: {type(self.completed)}"
            )
