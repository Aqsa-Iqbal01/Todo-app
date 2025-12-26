# Todo CLI App

This is a command-line todo application that allows users to manage their tasks through a simple interface.

## Features
- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Requirements
- Python 3.13 or higher

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed

## Usage
Run the application using Python:

```bash
python src/main.py
```

The application will start an interactive menu where you can:
1. Add Task - Create new tasks with title and description
2. View Tasks - See all tasks with their status
3. Update Task - Modify existing tasks
4. Delete Task - Remove tasks from the list
5. Mark Task Complete/Incomplete - Toggle task status
6. Exit - Quit the application

## Project Structure
```
src/
├── main.py              # CLI entry point and menu system
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_service.py  # Task business logic operations
└── cli/
    └── menu.py          # CLI interface and user interaction

tests/
├── unit/
│   ├── test_task.py     # Task model tests
│   └── test_task_service.py # Task service tests
└── integration/
    └── test_cli.py      # CLI integration tests
```

## Testing
To run the unit tests:
```bash
python -m unittest discover tests/unit
```

To run the integration tests:
```bash
python -m unittest discover tests/integration
```

To run all tests:
```bash
python -m unittest discover tests
```

## Architecture
The application follows a clean architecture pattern:
- **Models**: Handle data representation (Task model)
- **Services**: Handle business logic (TaskService)
- **CLI**: Handle user interaction (Menu class)

## In-Memory Storage
Tasks are stored in memory during the application session and are cleared when the application exits.