import pytest
from src.todo_cli.task import Task


class TestTask:
    """Unit tests for the Task class."""

    def test_create_task_valid(self):
        """Test creating a task with valid parameters."""
        task = Task(1, "Test description")
        assert task.id == 1
        assert task.description == "Test description"
        assert task.status == False  # Default status is incomplete
        assert task.created_at is not None

    def test_create_task_with_status(self):
        """Test creating a task with explicit status."""
        task = Task(1, "Test description", True)
        assert task.id == 1
        assert task.description == "Test description"
        assert task.status == True

    def test_task_mark_complete(self):
        """Test marking a task as complete."""
        task = Task(1, "Test description")
        assert task.status == False
        task.mark_complete()
        assert task.status == True

    def test_task_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(1, "Test description", True)
        assert task.status == True
        task.mark_incomplete()
        assert task.status == False

    def test_task_string_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test description", False)
        assert str(task) == "[O] 1. Test description"

        task.mark_complete()
        assert str(task) == "[X] 1. Test description"

    def test_task_repr(self):
        """Test the developer-friendly representation of a task."""
        task = Task(1, "Test description", True)
        repr_str = repr(task)
        assert "Task(id=1, description='Test description', status=True)" in repr_str

    def test_task_to_dict(self):
        """Test converting a task to dictionary."""
        task = Task(1, "Test description", True)
        task_dict = task.to_dict()
        assert task_dict["id"] == 1
        assert task_dict["description"] == "Test description"
        assert task_dict["status"] == True
        assert "created_at" in task_dict

    def test_task_equality(self):
        """Test equality comparison between tasks."""
        task1 = Task(1, "Test description", False)
        task2 = Task(1, "Test description", False)
        task3 = Task(2, "Test description", False)

        assert task1 == task2
        assert task1 != task3

    def test_task_id_validation(self):
        """Test validation of task ID."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(0, "Test description")

        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(-1, "Test description")

        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task("invalid", "Test description")

    def test_task_description_validation(self):
        """Test validation of task description."""
        # Empty description
        with pytest.raises(ValueError, match="Description cannot be empty"):
            Task(1, "")

        # Non-string description
        with pytest.raises(ValueError, match="Description must be a string"):
            Task(1, 123)

        # Too long description
        with pytest.raises(ValueError, match="Description exceeds maximum length of 256 characters"):
            Task(1, "A" * 257)

        # Invalid characters (newline)
        with pytest.raises(ValueError, match="Description contains invalid characters"):
            Task(1, "Test\ndescription")

        # Valid description
        task = Task(1, "Valid description")
        assert task.description == "Valid description"

    def test_task_description_max_length(self):
        """Test that descriptions up to 256 characters are allowed."""
        description = "A" * 256
        task = Task(1, description)
        assert task.description == description

        # 257 characters should fail
        with pytest.raises(ValueError):
            Task(1, "A" * 257)