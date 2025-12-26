#!/usr/bin/env python3
"""
Task Model - Represents a single todo item

This module defines the Task class that represents a single todo item
with id, title, description, and status fields.
"""


class Task:
    """
    Represents a single todo item that users can manage through the CLI application.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title/name of the task
        description (str): Detailed description of the task
        status (str): Current status of the task ("incomplete" or "complete")
    """

    def __init__(self, task_id, title, description="", status="incomplete"):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title/name of the task (required)
            description (str): Detailed description of the task (optional)
            status (str): Current status of the task ("incomplete" or "complete")

        Raises:
            ValueError: If title is empty or None, or if status is invalid
        """
        if not title or title.strip() == "":
            raise ValueError("Task title cannot be empty")

        if status not in ["incomplete", "complete"]:
            raise ValueError(f"Status must be 'incomplete' or 'complete', got '{status}'")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.status = status

    def toggle_status(self):
        """
        Toggle the task status between 'incomplete' and 'complete'.

        Returns:
            str: The new status after toggling
        """
        if self.status == "incomplete":
            self.status = "complete"
        else:
            self.status = "incomplete"
        return self.status

    def __str__(self):
        """
        String representation of the task for display purposes.

        Returns:
            str: Formatted string representation of the task
        """
        status_symbol = "✓" if self.status == "complete" else "○"
        return f"[{status_symbol}] {self.id}. {self.title} - {self.description or 'No description'}"

    def to_dict(self):
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create a Task instance from a dictionary representation.

        Args:
            data (dict): Dictionary containing task data

        Returns:
            Task: Task instance created from the dictionary
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "incomplete")
        )