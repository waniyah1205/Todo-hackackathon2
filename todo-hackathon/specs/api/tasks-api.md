# Task API Specification (Phase 2 — REST Backend)

## Base URL
/api/tasks

## Endpoints

### 1. GET /api/tasks
Returns a list of all tasks.

### 2. GET /api/tasks/{id}
Returns a single task by ID.

### 3. POST /api/tasks
Create a new task.
Body:
{
  "title": "string",
  "description": "string"
}

### 4. PUT /api/tasks/{id}
Update a task fully.

### 5. PATCH /api/tasks/{id}/toggle
Toggle completed/incomplete.

### 6. DELETE /api/tasks/{id}
Delete a task.

## Validation Rules
- Title required (1–200 chars)
- Description optional
