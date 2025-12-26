#!/usr/bin/env python3
"""
CLI Menu - Text-based menu interface for user interaction

This module contains the Menu class that provides a text-based interface
for users to interact with the task management system.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.task_service import TaskService


class Menu:
    """
    Provides a text-based menu interface for users to interact with the task management system.

    Attributes:
        task_service (TaskService): Instance of TaskService to manage tasks
    """

    def __init__(self):
        """
        Initialize the Menu with a TaskService instance.
        """
        self.task_service = TaskService()

    def display_menu(self):
        """
        Display the main menu with all available operations.
        """
        print("\n" + "="*50)
        print("TODO CLI Application")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("="*50)

    def get_user_choice(self):
        """
        Get the user's menu choice with input validation.

        Returns:
            int: The user's menu choice (1-6), or -1 for invalid input
        """
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                return -1
        except ValueError:
            print("Invalid input. Please enter a number.")
            return -1

    def add_task(self):
        """
        Handle the Add Task operation.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task '{task.title}' added successfully with ID {task.id}")
        except ValueError as e:
            print(f"Error adding task: {e}")

    def view_tasks(self):
        """
        Handle the View Tasks operation.
        """
        print("\n--- All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            print(task)

    def update_task(self):
        """
        Handle the Update Task operation.
        """
        print("\n--- Update Task ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks available to update.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("Enter the ID of the task to update: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"No task found with ID {task_id}")
            return

        # Get new values or keep existing ones
        new_title = input(f"Enter new title (current: '{task.title}'): ").strip()
        if new_title == "":
            new_title = task.title

        new_description = input(f"Enter new description (current: '{task.description}'): ").strip()
        if new_description == "":
            new_description = task.description

        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print(f"Task updated successfully: {updated_task}")
        except ValueError as e:
            print(f"Error updating task: {e}")

    def delete_task(self):
        """
        Handle the Delete Task operation.
        """
        print("\n--- Delete Task ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks available to delete.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("Enter the ID of the task to delete: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        if self.task_service.delete_task(task_id):
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print(f"No task found with ID {task_id}")

    def toggle_task_status(self):
        """
        Handle the Mark Task Complete/Incomplete operation.
        """
        print("\n--- Toggle Task Status ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks available to update.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("Enter the ID of the task to toggle: "))
        except ValueError:
            print("Invalid input. Please enter a valid task ID.")
            return

        new_status = self.task_service.toggle_task_status(task_id)
        if new_status is not None:
            print(f"Task status updated to '{new_status}' successfully.")
        else:
            print(f"No task found with ID {task_id}")

    def run(self):
        """
        Run the main menu loop until the user chooses to exit.
        """
        print("Welcome to the Todo CLI Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_task_status()
            elif choice == 6:
                print("Thank you for using the Todo CLI Application. Goodbye!")
                break
            else:
                print("Please try again.")

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")