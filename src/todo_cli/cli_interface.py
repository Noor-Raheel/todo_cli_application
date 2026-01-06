from .task_list import TaskList
from typing import Optional
import sys


class CLIInterface:
    """
    Handles command-line interface interaction for the todo application.
    Processes user commands and delegates to appropriate TaskList methods.
    """

    def __init__(self, task_list: TaskList):
        """
        Initialize the CLI interface with a task list.

        Args:
            task_list (TaskList): The task list to operate on
        """
        self.task_list = task_list

    def parse_command(self, command_line: str) -> tuple:
        """
        Parse a command line into command and arguments.

        Args:
            command_line (str): The command line to parse

        Returns:
            tuple: (command, args) where command is the action and args are the arguments
        """
        if not command_line.strip():
            return "help", []

        parts = command_line.strip().split()
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        return command, args

    def execute_command(self, command: str, args: list) -> bool:
        """
        Execute a command with the given arguments.

        Args:
            command (str): The command to execute
            args (list): The arguments for the command

        Returns:
            bool: True if the command was successful, False if it should exit
        """
        try:
            if command == "add":
                return self._add_task(args)
            elif command in ["list", "ls"]:
                return self._list_tasks()
            elif command in ["complete", "done"]:
                return self._mark_complete(args)
            elif command in ["incomplete", "undone"]:
                return self._mark_incomplete(args)
            elif command in ["delete", "del", "remove"]:
                return self._delete_task(args)
            elif command in ["update", "edit"]:
                return self._update_task(args)
            elif command in ["help", "h", "?"]:
                return self._show_help()
            elif command in ["quit", "exit", "q"]:
                return False  # Signal to exit
            elif command == "clear":
                return self._clear_tasks()
            else:
                print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")
                return True
        except ValueError as e:
            # Handle validation errors from TaskList methods
            print(str(e))
            return True
        except Exception as e:
            print(f"Error: An unexpected error occurred: {str(e)}")
            return True

    def _add_task(self, args: list) -> bool:
        """Add a new task."""
        if not args:
            print("Error: Please provide a task description. Usage: add <description>")
            return True

        description = " ".join(args)
        try:
            task = self.task_list.add_task(description)
            print(f"Added task: {task}")
        except ValueError as e:
            print(str(e))
        return True

    def _list_tasks(self) -> bool:
        """List all tasks."""
        tasks = self.task_list.list_tasks()
        if not tasks:
            print("No tasks in the list.")
        else:
            print("Your tasks:")
            for task in tasks:
                print(f"  {task}")
        return True

    def _mark_complete(self, args: list) -> bool:
        """Mark a task as complete."""
        if not args:
            print("Error: Please provide a task ID. Usage: complete <id>")
            return True

        try:
            task_id = int(args[0])
            if self.task_list.mark_complete(task_id):
                task = self.task_list.get_task(task_id)
                if task:
                    print(f"Marked task as complete: {task}")
                else:
                    print(f"Error: Task with ID {task_id} not found")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError:
            print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid number.")
        return True

    def _mark_incomplete(self, args: list) -> bool:
        """Mark a task as incomplete."""
        if not args:
            print("Error: Please provide a task ID. Usage: incomplete <id>")
            return True

        try:
            task_id = int(args[0])
            if self.task_list.mark_incomplete(task_id):
                task = self.task_list.get_task(task_id)
                if task:
                    print(f"Marked task as incomplete: {task}")
                else:
                    print(f"Error: Task with ID {task_id} not found")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError:
            print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid number.")
        return True

    def _delete_task(self, args: list) -> bool:
        """Delete a task."""
        if not args:
            print("Error: Please provide a task ID. Usage: delete <id>")
            return True

        try:
            task_id = int(args[0])
            if self.task_list.delete_task(task_id):
                print(f"Deleted task with ID {task_id}")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError:
            print(f"Error: Invalid task ID '{args[0]}'. Please provide a valid number.")
        return True

    def _update_task(self, args: list) -> bool:
        """Update a task description."""
        if len(args) < 2:
            print("Error: Please provide a task ID and new description. Usage: update <id> <new description>")
            return True

        try:
            task_id = int(args[0])
            new_description = " ".join(args[1:])
            if self.task_list.update_task(task_id, new_description):
                task = self.task_list.get_task(task_id)
                if task:
                    print(f"Updated task: {task}")
                else:
                    print(f"Error: Task with ID {task_id} not found")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(str(e))
        return True

    def _show_help(self) -> bool:
        """Show help information."""
        help_text = """
Todo CLI Application - Available Commands:

  add <description>        - Add a new task
  list / ls               - List all tasks
  complete <id> / done    - Mark a task as complete
  incomplete <id> / undone - Mark a task as incomplete
  delete <id> / del       - Delete a task
  update <id> <desc>      - Update a task description
  clear                   - Clear all tasks
  help / h / ?            - Show this help message
  quit / exit / q         - Exit the application

Examples:
  add Buy groceries
  list
  complete 1
  delete 2
  update 3 Buy milk and bread
"""
        print(help_text)
        return True

    def _clear_tasks(self) -> bool:
        """Clear all tasks (not implemented in TaskList, just show message)."""
        print("Error: Clear command not implemented. Please delete tasks individually.")
        return True

    def run(self):
        """Run the main command loop."""
        print("Welcome to the Todo CLI Application!")
        print("Type 'help' for available commands or 'quit' to exit.")

        while True:
            try:
                command_line = input("\ntodo> ").strip()
                if not command_line:
                    continue

                command, args = self.parse_command(command_line)
                should_continue = self.execute_command(command, args)

                if not should_continue:
                    print("Goodbye!")
                    break
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break