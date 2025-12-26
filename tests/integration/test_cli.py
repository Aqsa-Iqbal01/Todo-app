#!/usr/bin/env python3
"""
Integration tests for the CLI menu system.

This module contains integration tests for the CLI menu to ensure
the menu system works correctly with the task service.
"""
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.cli.menu import Menu


class TestCLIMenuIntegration(unittest.TestCase):
    """
    Integration tests for the CLI Menu system.
    """

    def setUp(self):
        """
        Set up a fresh Menu instance for each test.
        """
        self.menu = Menu()

    def test_add_task_through_cli(self):
        """
        Test adding a task through the CLI interface.
        """
        # Mock user input for adding a task
        with patch('builtins.input', side_effect=['Test Task', 'Test Description']):
            # Capture printed output
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                # Call the add_task method directly since we're testing the UI logic
                self.menu.add_task()

                # Check that the task was added
                tasks = self.menu.task_service.get_all_tasks()
                self.assertEqual(len(tasks), 1)
                self.assertEqual(tasks[0].title, 'Test Task')
                self.assertEqual(tasks[0].description, 'Test Description')
                self.assertEqual(tasks[0].status, 'incomplete')

    def test_view_tasks_through_cli(self):
        """
        Test viewing tasks through the CLI interface.
        """
        # Add some tasks first
        self.menu.task_service.add_task("Task 1", "Description 1")
        self.menu.task_service.add_task("Task 2", "Description 2")

        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.menu.view_tasks()
            output = mock_stdout.getvalue()

            # Check that tasks are displayed
            self.assertIn("Task 1", output)
            self.assertIn("Task 2", output)
            self.assertIn("Description 1", output)
            self.assertIn("Description 2", output)

    def test_update_task_through_cli(self):
        """
        Test updating a task through the CLI interface.
        """
        # Add a task first
        task = self.menu.task_service.add_task("Original Title", "Original Description")

        # Mock user input for updating the task
        with patch('builtins.input', side_effect=[str(task.id), 'Updated Title', 'Updated Description']):
            # Capture printed output
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                self.menu.update_task()

                # Check that the task was updated
                updated_task = self.menu.task_service.get_task_by_id(task.id)
                self.assertEqual(updated_task.title, 'Updated Title')
                self.assertEqual(updated_task.description, 'Updated Description')

    def test_delete_task_through_cli(self):
        """
        Test deleting a task through the CLI interface.
        """
        # Add a task first
        task = self.menu.task_service.add_task("Task to Delete", "Description")

        # Mock user input for deleting the task
        with patch('builtins.input', side_effect=[str(task.id)]):
            # Capture printed output
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                self.menu.delete_task()

                # Check that the task was deleted
                tasks = self.menu.task_service.get_all_tasks()
                self.assertEqual(len(tasks), 0)

    def test_toggle_task_status_through_cli(self):
        """
        Test toggling task status through the CLI interface.
        """
        # Add a task first
        task = self.menu.task_service.add_task("Test Task", "Description")

        # Mock user input for toggling status
        with patch('builtins.input', side_effect=[str(task.id)]):
            # Capture printed output
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                self.menu.toggle_task_status()

                # Check that the status was toggled
                self.assertEqual(task.status, 'complete')

        # Toggle again to make sure it works both ways
        with patch('builtins.input', side_effect=[str(task.id)]):
            # Capture printed output
            with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
                self.menu.toggle_task_status()

                # Check that the status was toggled back
                self.assertEqual(task.status, 'incomplete')

    def test_display_menu_shows_correct_options(self):
        """
        Test that the menu displays the correct options.
        """
        # Capture printed output
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.menu.display_menu()
            output = mock_stdout.getvalue()

            # Check that all required menu options are present
            self.assertIn("1. Add Task", output)
            self.assertIn("2. View Tasks", output)
            self.assertIn("3. Update Task", output)
            self.assertIn("4. Delete Task", output)
            self.assertIn("5. Mark Task Complete/Incomplete", output)
            self.assertIn("6. Exit", output)

    def test_get_user_choice_valid_input(self):
        """
        Test getting a valid user choice from the menu.
        """
        with patch('builtins.input', return_value='1'):
            choice = self.menu.get_user_choice()
            self.assertEqual(choice, 1)

    def test_get_user_choice_invalid_input(self):
        """
        Test handling of invalid user input.
        """
        with patch('builtins.input', return_value='99'):
            choice = self.menu.get_user_choice()
            self.assertEqual(choice, -1)

    def test_get_user_choice_non_numeric_input(self):
        """
        Test handling of non-numeric user input.
        """
        with patch('builtins.input', return_value='abc'):
            choice = self.menu.get_user_choice()
            self.assertEqual(choice, -1)


if __name__ == "__main__":
    unittest.main()