
#!/usr/bin/env python3
"""
Unit tests for the TaskService.

This module contains unit tests for the TaskService class to ensure
it functions correctly according to the specification.
"""
import unittest
from src.services.task_service import TaskService


class TestTaskService(unittest.TestCase):
    """
    Unit tests for the TaskService class.
    """

    def setUp(self):
        """
        Set up a fresh TaskService instance for each test.
        """
        self.service = TaskService()

    def test_add_task_with_valid_data(self):
        """
        Test adding a task with valid data.
        """
        task = self.service.add_task("Test Title", "Test Description")
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertEqual(task.status, "incomplete")
        self.assertEqual(len(self.service.get_all_tasks()), 1)

    def test_add_task_with_empty_description(self):
        """
        Test adding a task with empty description.
        """
        task = self.service.add_task("Test Title")
        self.assertEqual(task.description, "")
        self.assertEqual(len(self.service.get_all_tasks()), 1)

    def test_add_task_fails_with_empty_title(self):
        """
        Test that adding a task with empty title raises ValueError.
        """
        with self.assertRaises(ValueError):
            self.service.add_task("")

    def test_add_task_fails_with_none_title(self):
        """
        Test that adding a task with None title raises ValueError.
        """
        with self.assertRaises(ValueError):
            self.service.add_task(None)

    def test_get_all_tasks_initially_empty(self):
        """
        Test that initially there are no tasks.
        """
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_all_tasks_after_adding_tasks(self):
        """
        Test getting all tasks after adding some.
        """
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_get_task_by_id_exists(self):
        """
        Test getting a task by its ID when it exists.
        """
        task = self.service.add_task("Test Title")
        retrieved_task = self.service.get_task_by_id(task.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.title, task.title)

    def test_get_task_by_id_not_exists(self):
        """
        Test getting a task by its ID when it doesn't exist.
        """
        retrieved_task = self.service.get_task_by_id(999)
        self.assertIsNone(retrieved_task)

    def test_update_task_title(self):
        """
        Test updating a task's title.
        """
        task = self.service.add_task("Original Title", "Original Description")
        updated_task = self.service.update_task(task.id, title="Updated Title")

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Original Description")

    def test_update_task_description(self):
        """
        Test updating a task's description.
        """
        task = self.service.add_task("Original Title", "Original Description")
        updated_task = self.service.update_task(task.id, description="Updated Description")

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Original Title")
        self.assertEqual(updated_task.description, "Updated Description")

    def test_update_task_both_fields(self):
        """
        Test updating both title and description of a task.
        """
        task = self.service.add_task("Original Title", "Original Description")
        updated_task = self.service.update_task(
            task.id,
            title="Updated Title",
            description="Updated Description"
        )

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")

    def test_update_task_not_exists(self):
        """
        Test updating a task that doesn't exist.
        """
        result = self.service.update_task(999, title="New Title")
        self.assertIsNone(result)

    def test_update_task_fails_with_empty_title(self):
        """
        Test that updating a task with empty title raises ValueError.
        """
        task = self.service.add_task("Original Title")
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="")

    def test_delete_task_exists(self):
        """
        Test deleting a task that exists.
        """
        task = self.service.add_task("Test Title")
        result = self.service.delete_task(task.id)

        self.assertTrue(result)
        self.assertEqual(len(self.service.get_all_tasks()), 0)

    def test_delete_task_not_exists(self):
        """
        Test deleting a task that doesn't exist.
        """
        result = self.service.delete_task(999)
        self.assertFalse(result)

    def test_toggle_task_status_exists(self):
        """
        Test toggling status of a task that exists.
        """
        task = self.service.add_task("Test Title", "Test Description")
        new_status = self.service.toggle_task_status(task.id)

        self.assertEqual(new_status, "complete")
        self.assertEqual(task.status, "complete")

    def test_toggle_task_status_not_exists(self):
        """
        Test toggling status of a task that doesn't exist.
        """
        result = self.service.toggle_task_status(999)
        self.assertIsNone(result)

    def test_unique_ids_generation(self):
        """
        Test that tasks get unique IDs.
        """
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        ids = [task1.id, task2.id, task3.id]
        self.assertEqual(len(ids), len(set(ids)))  # All IDs should be unique
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_in_memory_storage_persists_during_session(self):
        """
        Test that tasks persist during the application session.
        """
        # Add tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")

        # Verify they exist
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)

        # Verify specific tasks exist
        retrieved_task1 = self.service.get_task_by_id(task1.id)
        retrieved_task2 = self.service.get_task_by_id(task2.id)
        self.assertIsNotNone(retrieved_task1)
        self.assertIsNotNone(retrieved_task2)
        self.assertEqual(retrieved_task1.title, "Task 1")
        self.assertEqual(retrieved_task2.title, "Task 2")

        # Update a task
        updated_task = self.service.update_task(task1.id, title="Updated Task 1")
        self.assertEqual(updated_task.title, "Updated Task 1")

        # Verify the update persisted
        retrieved_task1 = self.service.get_task_by_id(task1.id)
        self.assertEqual(retrieved_task1.title, "Updated Task 1")

        # Toggle status
        new_status = self.service.toggle_task_status(task2.id)
        self.assertEqual(new_status, "complete")

        # Verify the status change persisted
        retrieved_task2 = self.service.get_task_by_id(task2.id)
        self.assertEqual(retrieved_task2.status, "complete")

    def test_task_id_generation_and_uniqueness(self):
        """
        Test that task IDs are generated and remain unique during the session.
        """
        task_ids = []
        for i in range(10):
            task = self.service.add_task(f"Task {i}")
            task_ids.append(task.id)

        # Check that all IDs are unique
        self.assertEqual(len(task_ids), len(set(task_ids)))

        # Check that IDs are sequential starting from 1
        expected_ids = list(range(1, 11))
        self.assertEqual(sorted(task_ids), expected_ids)


if __name__ == "__main__":
    unittest.main()