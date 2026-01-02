# Database Schema (Phase 2)

Table: tasks

Columns:
- id: int, primary key, auto increment
- title: string (1–200)
- description: text, nullable
- completed: boolean, default false
- created_at: timestamp
- updated_at: timestamp
