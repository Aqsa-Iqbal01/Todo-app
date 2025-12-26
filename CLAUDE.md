# Claude Code Instructions for Todo CLI App

This document provides instructions for running Claude Code and the Spec-Kit Plus workflow on the Todo CLI App project.

## Project Overview
The Todo CLI App is a command-line todo application built with Python that allows users to manage their tasks through a simple interface. The application supports adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Project Structure
```
specs/001-todo-cli-app/    # Specification files
├── spec.md               # Feature specification
├── plan.md               # Implementation plan
├── data-model.md         # Data model definition
├── research.md           # Research and decisions
├── tasks.md              # Task breakdown
└── checklists/           # Quality checklists
src/                      # Source code
├── main.py               # Entry point
├── models/               # Data models
│   └── task.py
├── services/             # Business logic
│   └── task_service.py
└── cli/                  # User interface
    └── menu.py
tests/                    # Test files
├── unit/                 # Unit tests
└── integration/          # Integration tests
```

## Claude Code Commands

### To run the application:
```bash
python src/main.py
```

### To run tests:
```bash
# Run all tests
python -m unittest discover tests

# Run unit tests
python -m unittest discover tests/unit

# Run integration tests
python -m unittest discover tests/integration
```

## Spec-Kit Plus Workflow

### 1. Planning Phase
- `/sp.specify` - Create or update feature specification
- `/sp.plan` - Generate implementation plan
- `/sp.reverse-engineer` - Reverse engineer existing codebase

### 2. Task Generation Phase
- `/sp.tasks` - Generate actionable tasks from specifications

### 3. Implementation Phase
- `/sp.implement` - Execute implementation plan
- `/sp.git.commit_pr` - Create commits and pull requests

### 4. Quality Assurance
- `/sp.checklist` - Generate custom checklists
- `/sp.analyze` - Analyze consistency across artifacts
- `/sp.adr` - Create architectural decision records

## Project Specifics

### Tech Stack
- Language: Python 3.13+
- Dependencies: Standard library only
- Storage: In-memory only
- Testing: Built-in unittest module

### Architecture
- Clean architecture with separation of concerns
- Models: Handle data representation
- Services: Handle business logic
- CLI: Handle user interaction

### Key Files to Modify
- `src/models/task.py` - Task data model
- `src/services/task_service.py` - Task business logic
- `src/cli/menu.py` - User interface
- `src/main.py` - Entry point

## Development Guidelines
- Follow clean code principles
- Maintain separation of concerns
- Write tests before implementation (TDD)
- Use in-memory storage only (no persistent storage)
- Keep dependencies minimal (standard library only)
- Ensure cross-platform compatibility (Windows WSL2, Linux, macOS)
