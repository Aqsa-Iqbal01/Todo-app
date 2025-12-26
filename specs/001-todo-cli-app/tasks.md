---
description: "Task list for Todo CLI App implementation"
---

# Tasks: Todo CLI App

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Create src/models/ directory for data models
- [X] T003 Create src/services/ directory for business logic
- [X] T004 Create src/cli/ directory for CLI interface
- [X] T005 Create tests/unit/ directory for unit tests
- [X] T006 Create tests/integration/ directory for integration tests
- [X] T007 Create empty README.md file in project root
- [X] T008 Create empty CLAUDE.md file in project root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T009 Create Task data model in src/models/task.py
- [X] T010 Create TaskService in src/services/task_service.py
- [X] T011 Create CLI menu structure in src/cli/menu.py
- [X] T012 Create main.py entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and Manage Tasks (Priority: P1) 🎯 MVP

**Goal**: User can add, view, update, delete, and mark tasks as complete/incomplete through CLI

**Independent Test**: The application can be fully tested by running it in console mode and verifying all 5 basic operations work correctly (Add, Delete, Update, View, Mark Complete/Incomplete)

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T013 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [X] T014 [P] [US1] Unit test for TaskService in tests/unit/test_task_service.py

### Implementation for User Story 1

- [X] T015 [US1] Implement Task class with id, title, description, status fields in src/models/task.py
- [X] T016 [US1] Implement TaskService methods: add_task, get_all_tasks in src/services/task_service.py
- [X] T017 [US1] Implement TaskService methods: update_task, delete_task in src/services/task_service.py
- [X] T018 [US1] Implement TaskService method: toggle_task_status in src/services/task_service.py
- [X] T019 [US1] Implement CLI methods for adding tasks in src/cli/menu.py
- [X] T020 [US1] Implement CLI methods for viewing tasks in src/cli/menu.py
- [X] T021 [US1] Implement CLI methods for updating tasks in src/cli/menu.py
- [X] T022 [US1] Implement CLI methods for deleting tasks in src/cli/menu.py
- [X] T023 [US1] Implement CLI methods for marking tasks complete/incomplete in src/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Navigate CLI Menu (Priority: P2)

**Goal**: User can navigate through a simple text menu to select different operations for managing their tasks

**Independent Test**: User can start the application, see the menu options, select options, and perform operations without the application crashing

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T024 [P] [US2] Integration test for CLI menu in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T025 [US2] Implement main menu display with all 5 operations in src/cli/menu.py
- [X] T026 [US2] Implement menu input validation and error handling in src/cli/menu.py
- [X] T027 [US2] Implement menu loop that continues until user chooses to exit in src/cli/menu.py
- [X] T028 [US2] Integrate all TaskService operations with CLI menu in src/cli/menu.py
- [X] T029 [US2] Connect CLI menu to main.py entry point in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Persistent In-Memory Tasks (Priority: P3)

**Goal**: Tasks persist during the session until the user exits the application

**Independent Test**: User can add tasks, navigate away, and return to see their tasks still exist until application exit

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T030 [P] [US3] Unit test for in-memory storage in tests/unit/test_task_service.py

### Implementation for User Story 3

- [X] T031 [US3] Implement in-memory task storage in TaskService in src/services/task_service.py
- [X] T032 [US3] Ensure tasks persist during application session in src/services/task_service.py
- [X] T033 [US3] Clear tasks when application exits in src/main.py
- [X] T034 [US3] Add task ID generation and uniqueness validation in src/models/task.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T035 [P] Add documentation to all classes and methods in src/models/task.py
- [X] T036 [P] Add documentation to all classes and methods in src/services/task_service.py
- [X] T037 [P] Add documentation to all classes and methods in src/cli/menu.py
- [X] T038 [P] Add documentation to main.py entry point in src/main.py
- [X] T039 Create README.md with setup and usage instructions in README.md
- [X] T040 Create CLAUDE.md with Claude Code instructions in CLAUDE.md
- [X] T041 Run application and validate all features work correctly
- [X] T042 Test application in WSL2 environment for compatibility

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement Task class with id, title, description, status fields in src/models/task.py"
Task: "Implement TaskService methods: add_task, get_all_tasks in src/services/task_service.py"

# Launch all CLI methods for User Story 1 together:
Task: "Implement CLI methods for adding tasks in src/cli/menu.py"
Task: "Implement CLI methods for viewing tasks in src/cli/menu.py"
Task: "Implement CLI methods for updating tasks in src/cli/menu.py"
Task: "Implement CLI methods for deleting tasks in src/cli/menu.py"
Task: "Implement CLI methods for marking tasks complete/incomplete in src/cli/menu.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence