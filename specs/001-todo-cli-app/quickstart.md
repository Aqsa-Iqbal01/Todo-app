# Quickstart: Todo CLI App

## Prerequisites
- Python 3.13 or higher
- Console/terminal access
- For Windows users: WSL2 compatibility supported

## Setup
1. Clone or download the project
2. Navigate to the project directory containing src/
3. Ensure Python 3.13+ is installed and accessible from command line

## Running the Application
1. Navigate to the project root directory
2. Run the application: `python src/main.py`
3. The CLI menu will display with available options

## Basic Usage
1. **Add a Task**: Select option 1, enter title and description
2. **View Tasks**: Select option 2 to see all tasks
3. **Update Task**: Select option 3, enter task ID and new details
4. **Delete Task**: Select option 4, enter task ID to remove
5. **Mark Complete**: Select option 5, enter task ID and status
6. **Exit**: Select option 6 to quit the application

## Example Workflow
```
$ python src/main.py
Welcome to Todo CLI App!
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
Choose an option: 1
Enter task title: Buy groceries
Enter task description: Milk, bread, eggs
Task added successfully with ID: 1
```

## Troubleshooting
- If getting "python: command not found", ensure Python is installed and in your PATH
- For Windows users experiencing issues, try running in WSL2 environment
- Application data is in-memory only and will be cleared upon exit