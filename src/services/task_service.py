#!/usr/bin/env python3
"""
Task Service - Business logic for task management

This module contains the TaskService class that handles all business logic
for task management operations.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task


class TaskService:
    """
    Service class that handles all business logic for task management operations.
    Uses in-memory storage for tasks during the application session.

    Attributes:
        tasks (list): List of Task objects stored in memory
        next_id (int): The next available ID for a new task
    """

    def __init__(self):
        """
        Initialize the TaskService with an empty in-memory storage.
        """
        self.tasks = []
        self.next_id = 1

    def add_task(self, title, description=""):
        """
        Add a new task to the in-memory storage.

        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If title is empty
        """
        if not title or title.strip() == "":
            raise ValueError("Task title cannot be empty")

        task = Task(self.next_id, title, description, "incomplete")
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self):
        """
        Get all tasks from in-memory storage.

        Returns:
            list: List of all Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id):
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            Task: The updated Task object, or None if task not found

        Raises:
            ValueError: If the new title is empty
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        # Update title if provided
        if title is not None:
            if not title or title.strip() == "":
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip() if description else ""

        return task

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self.tasks.remove(task)
        return True

    def toggle_task_status(self, task_id):
        """
        Toggle the status of a task between 'incomplete' and 'complete'.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            str: The new status after toggling, or None if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        return task.toggle_status()

    def get_next_id(self):
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available task ID
        """
        return self.next_id