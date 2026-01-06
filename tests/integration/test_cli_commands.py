import pytest
from src.todo_cli.task_list import TaskList
from src.todo_cli.cli_interface import CLIInterface


class TestCLICommands:
    """Integration tests for CLI commands."""

    def setup_method(self):
        """Set up a fresh task list and CLI interface for each test."""
        self.task_list = TaskList()
        self.cli = CLIInterface(self.task_list)

    def test_add_task_command(self):
        """Test the add task command through CLI."""
        # Test adding a valid task
        result = self.cli.execute_command("add", ["Buy groceries"])
        assert result == True  # Command should succeed

        # Verify the task was added
        tasks = self.task_list.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].description == "Buy groceries"
        assert tasks[0].status == False
        assert tasks[0].id == 1

    def test_add_task_empty_description(self):
        """Test adding a task with empty description."""
        # Capture print output to verify error message
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("add", [])

        output = f.getvalue()
        assert "Error: Please provide a task description" in output
        assert result == True  # Command should return True to continue

    def test_add_task_long_description(self):
        """Test adding a task with description that's too long."""
        import io
        import sys
        from contextlib import redirect_stdout

        long_desc = "A" * 257  # Exceeds 256 character limit
        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("add", [long_desc])

        output = f.getvalue()
        assert "Error: Task description exceeds maximum length" in output
        assert result == True  # Command should return True to continue

    def test_list_tasks_command(self):
        """Test the list tasks command through CLI."""
        # Add a few tasks first
        self.task_list.add_task("Task 1")
        self.task_list.add_task("Task 2")

        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("list", [])

        output = f.getvalue()
        assert "Your tasks:" in output
        assert "Task 1" in output
        assert "Task 2" in output
        assert result == True

    def test_list_empty_tasks(self):
        """Test listing tasks when there are no tasks."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("list", [])

        output = f.getvalue()
        assert "No tasks in the list." in output
        assert result == True

    def test_complete_task_command(self):
        """Test the complete task command through CLI."""
        # Add a task first
        self.task_list.add_task("Test task")

        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("complete", ["1"])

        output = f.getvalue()
        assert "Marked task as complete" in output
        assert result == True

        # Verify the task is now complete
        task = self.task_list.get_task(1)
        assert task is not None
        assert task.status == True

    def test_complete_nonexistent_task(self):
        """Test completing a task that doesn't exist."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("complete", ["999"])

        output = f.getvalue()
        assert "Error: Task with ID 999 not found" in output
        assert result == True

    def test_delete_task_command(self):
        """Test the delete task command through CLI."""
        # Add a task first
        self.task_list.add_task("Test task")

        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("delete", ["1"])

        output = f.getvalue()
        assert "Deleted task with ID 1" in output
        assert result == True

        # Verify the task is gone
        assert len(self.task_list.list_tasks()) == 0

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("delete", ["999"])

        output = f.getvalue()
        assert "Error: Task with ID 999 not found" in output
        assert result == True

    def test_update_task_command(self):
        """Test the update task command through CLI."""
        # Add a task first
        self.task_list.add_task("Old description")

        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("update", ["1", "New", "description"])

        output = f.getvalue()
        assert "Updated task" in output
        assert result == True

        # Verify the task was updated
        task = self.task_list.get_task(1)
        assert task is not None
        assert task.description == "New description"

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("update", ["999", "New", "description"])

        output = f.getvalue()
        assert "Error: Task with ID 999 not found" in output
        assert result == True

    def test_help_command(self):
        """Test the help command."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("help", [])

        output = f.getvalue()
        assert "Available Commands:" in output
        assert "add <description>" in output
        assert result == True

    def test_invalid_command(self):
        """Test an invalid command."""
        import io
        import sys
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            result = self.cli.execute_command("invalidcommand", [])

        output = f.getvalue()
        assert "Error: Unknown command" in output
        assert result == True