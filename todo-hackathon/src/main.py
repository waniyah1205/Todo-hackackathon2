from datetime import datetime
from models import Task


class TaskManager:
    """Manages in-memory task storage and operations."""
    
    def __init__(self):
        self.tasks = []
        self.next_id = 1
    
    def add_task(self, title, description=""):
        """Add a new task with validation."""
        if not title or not title.strip():
            return False, "Error: Title cannot be empty."
        
        title = title.strip()
        if len(title) < 1 or len(title) > 200:
            return False, "Error: Title must be between 1 and 200 characters."
        
        task = Task(
            id=self.next_id,
            title=title,
            description=description.strip()
        )
        self.tasks.append(task)
        self.next_id += 1
        return True, f"Task added successfully (ID: {task.id})"
    
    def list_tasks(self):
        """List all tasks."""
        if not self.tasks:
            return "No tasks found."
        
        output = []
        output.append("\n" + "=" * 60)
        output.append("ALL TASKS")
        output.append("=" * 60)
        
        for task in self.tasks:
            status = "[✓]" if task.completed else "[ ]"
            output.append(f"\nID: {task.id} {status}")
            output.append(f"Title: {task.title}")
            if task.description:
                output.append(f"Description: {task.description}")
            output.append(f"Status: {'Completed' if task.completed else 'Incomplete'}")
        
        output.append("=" * 60 + "\n")
        return "\n".join(output)
    
    def find_task(self, task_id):
        """Find task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id, new_title, new_description=""):
        """Update an existing task."""
        task = self.find_task(task_id)
        if not task:
            return False, f"Error: Task with ID {task_id} not found."
        
        if not new_title or not new_title.strip():
            return False, "Error: Title cannot be empty."
        
        new_title = new_title.strip()
        if len(new_title) < 1 or len(new_title) > 200:
            return False, "Error: Title must be between 1 and 200 characters."
        
        task.title = new_title
        task.description = new_description.strip()
        task.updated_at = datetime.now()
        return True, f"Task {task_id} updated successfully."
    
    def delete_task(self, task_id):
        """Delete a task by ID."""
        task = self.find_task(task_id)
        if not task:
            return False, f"Error: Task with ID {task_id} not found."
        
        self.tasks.remove(task)
        return True, f"Task {task_id} deleted successfully."
    
    def toggle_task(self, task_id):
        """Toggle task completion status."""
        task = self.find_task(task_id)
        if not task:
            return False, f"Error: Task with ID {task_id} not found."
        
        task.completed = not task.completed
        task.updated_at = datetime.now()
        status = "completed" if task.completed else "incomplete"
        return True, f"Task {task_id} marked as {status}."


def parse_command(user_input):
    """Parse user input into command and arguments."""
    parts = user_input.strip().split(maxsplit=1)
    if not parts:
        return None, []
    
    command = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    return command, args


def handle_add(manager, args):
    """Handle add command."""
    if not args:
        print("Usage: add <title> [description]")
        return
    
    parts = args.split(maxsplit=1)
    title = parts[0]
    description = parts[1] if len(parts) > 1 else ""
    
    success, message = manager.add_task(title, description)
    print(message)


def handle_update(manager, args):
    """Handle update command."""
    if not args:
        print("Usage: update <id> <new title> [new description]")
        return
    
    parts = args.split(maxsplit=2)
    if len(parts) < 2:
        print("Usage: update <id> <new title> [new description]")
        return
    
    try:
        task_id = int(parts[0])
    except ValueError:
        print("Error: ID must be an integer.")
        return
    
    new_title = parts[1]
    new_description = parts[2] if len(parts) > 2 else ""
    
    success, message = manager.update_task(task_id, new_title, new_description)
    print(message)


def handle_delete(manager, args):
    """Handle delete command."""
    if not args:
        print("Usage: delete <id>")
        return
    
    try:
        task_id = int(args.strip())
    except ValueError:
        print("Error: ID must be an integer.")
        return
    
    success, message = manager.delete_task(task_id)
    print(message)


def handle_toggle(manager, args):
    """Handle toggle command."""
    if not args:
        print("Usage: toggle <id>")
        return
    
    try:
        task_id = int(args.strip())
    except ValueError:
        print("Error: ID must be an integer.")
        return
    
    success, message = manager.toggle_task(task_id)
    print(message)


def main():
    """Main CLI application loop."""
    manager = TaskManager()
    
    print("=" * 60)
    print("TASK MANAGER - Phase 1 CLI")
    print("=" * 60)
    print("Commands: add, list, update, delete, toggle, exit")
    print("=" * 60 + "\n")
    
    while True:
        try:
            user_input = input("task> ").strip()
            
            if not user_input:
                continue
            
            command, args = parse_command(user_input)
            
            if command in ["exit", "quit"]:
                print("Goodbye!")
                break
            
            elif command == "add":
                handle_add(manager, args)
            
            elif command == "list":
                print(manager.list_tasks())
            
            elif command == "update":
                handle_update(manager, args)
            
            elif command == "delete":
                handle_delete(manager, args)
            
            elif command == "toggle":
                handle_toggle(manager, args)
            
            else:
                print("Invalid command.")
                print("Available commands: add, list, update, delete, toggle, exit")
        
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main() 