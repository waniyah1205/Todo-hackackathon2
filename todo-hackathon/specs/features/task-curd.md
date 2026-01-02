# Feature: Task CRUD Operations

## User Stories
- As a user, I can add a task with a title.
- As a user, I can list all tasks.
- As a user, I can update a task.
- As a user, I can delete a task.
- As a user, I can mark tasks as completed or uncompleted.

## Acceptance Criteria
- Title is required (1–200 chars)
- Description is optional
- Tasks stored IN MEMORY only (no database)
- CLI commands supported:
  - add
  - list
  - update <id>
  - delete <id>
  - toggle <id>
  - exit
