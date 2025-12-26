# Data Model: Todo CLI App

## Task Entity

**Definition**: Represents a single todo item that users can manage through the CLI application

**Fields**:
- `id`: Integer - Unique identifier for the task (auto-generated)
- `title`: String - Title/name of the task (required)
- `description`: String - Detailed description of the task (optional, can be empty)
- `status`: String - Current status of the task ("incomplete" or "complete")

**Relationships**: None (standalone entity)

**Validation Rules**:
- `id` must be unique within the application session
- `title` must not be empty or None
- `status` must be either "incomplete" or "complete" (case-sensitive)

**State Transitions**:
- Default state: "incomplete" when created
- Can transition from "incomplete" to "complete"
- Can transition from "complete" to "incomplete"

## In-Memory Storage

**Structure**: List/Collection of Task objects maintained during application runtime

**Behavior**:
- Tasks persist only during the current application session
- Tasks are cleared when the application exits
- No persistence between application runs (as specified in requirements)