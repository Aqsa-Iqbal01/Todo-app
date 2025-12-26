# Task CLI API Contracts

## CLI Commands Interface

### Add Task
- **Command**: User selects option 1 or types "add"
- **Input**: Title (required), Description (optional)
- **Output**: Success message with task ID, or error message
- **Error cases**: Empty title

### View Tasks
- **Command**: User selects option 2 or types "view"
- **Input**: None
- **Output**: List of all tasks with ID, title, status, and description
- **Error cases**: No tasks available

### Update Task
- **Command**: User selects option 3 or types "update"
- **Input**: Task ID, new title (optional), new description (optional)
- **Output**: Success message, or error message
- **Error cases**: Invalid task ID, task doesn't exist

### Delete Task
- **Command**: User selects option 4 or types "delete"
- **Input**: Task ID
- **Output**: Success message, or error message
- **Error cases**: Invalid task ID, task doesn't exist

### Mark Complete/Incomplete
- **Command**: User selects option 5 or types "mark"
- **Input**: Task ID, status (complete/incomplete)
- **Output**: Success message, or error message
- **Error cases**: Invalid task ID, task doesn't exist, invalid status

### Exit Application
- **Command**: User selects option 6 or types "exit"
- **Input**: None
- **Output**: Goodbye message and application termination
- **Error cases**: None