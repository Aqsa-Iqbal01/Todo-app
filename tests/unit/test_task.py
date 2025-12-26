#!/usr/bin/env python3
"""
Unit tests for the Task model.

This module contains unit tests for the Task class to ensure
it functions correctly according to the specification.
"""
import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """

    def test_task_creation_with_valid_data(self):
        """
        Test creating a Task with valid data.
        """
        task = Task(1, "Test Title", "Test Description", "incomplete")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "incomplete")

    def test_task_creation_with_default_status(self):
        """
        Test creating a Task with default status.
        """
        task = Task(1, "Test Title", "Test Description")
        self.assertEqual(task.status, "incomplete")

    def test_task_creation_with_empty_description(self):
        """
        Test creating a Task with empty description.
        """
        task = Task(1, "Test Title")
        self.assertEqual(task.description, "")

    def test_task_creation_fails_with_empty_title(self):
        """
        Test that creating a Task with empty title raises ValueError.
        """
        with self.assertRaises(ValueError):
            Task(1, "")

    def test_task_creation_fails_with_none_title(self):
        """
        Test that creating a Task with None title raises ValueError.
        """
        with self.assertRaises(ValueError):
            Task(1, None)

    def test_task_creation_fails_with_invalid_status(self):
        """
        Test that creating a Task with invalid status raises ValueError.
        """
        with self.assertRaises(ValueError):
            Task(1, "Test Title", "Test Description", "invalid_status")

    def test_toggle_status_from_incomplete_to_complete(self):
        """
        Test toggling status from 'incomplete' to 'complete'.
        """
        task = Task(1, "Test Title", status="incomplete")
        new_status = task.toggle_status()
        self.assertEqual(new_status, "complete")
        self.assertEqual(task.status, "complete")

    def test_toggle_status_from_complete_to_incomplete(self):
        """
        Test toggling status from 'complete' to 'incomplete'.
        """
        task = Task(1, "Test Title", status="complete")
        new_status = task.toggle_status()
        self.assertEqual(new_status, "incomplete")
        self.assertEqual(task.status, "incomplete")

    def test_task_string_representation(self):
        """
        Test the string representation of a Task.
        """
        task = Task(1, "Test Title", "Test Description", "incomplete")
        expected = "[○] 1. Test Title - Test Description"
        self.assertEqual(str(task), expected)

    def test_task_string_representation_with_empty_description(self):
        """
        Test the string representation of a Task with empty description.
        """
        task = Task(1, "Test Title", "", "complete")
        expected = "[✓] 1. Test Title - No description"
        self.assertEqual(str(task), expected)

    def test_task_to_dict(self):
        """
        Test converting a Task to dictionary representation.
        """
        task = Task(1, "Test Title", "Test Description", "incomplete")
        expected_dict = {
            "id": 1,
            "title": "Test Title",
            "description": "Test Description",
            "status": "incomplete"
        }
        self.assertEqual(task.to_dict(), expected_dict)

    def test_task_from_dict(self):
        """
        Test creating a Task from dictionary representation.
        """
        data = {
            "id": 1,
            "title": "Test Title",
            "description": "Test Description",
            "status": "complete"
        }
        task = Task.from_dict(data)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "complete")


if __name__ == "__main__":
    unittest.main()