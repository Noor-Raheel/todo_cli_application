from datetime import datetime
import re


class Task:
    """
    Represents a single todo task with ID, description, status, and creation timestamp.
    """

    def __init__(self, task_id: int, description: str, status: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Sequential numeric identifier starting from 1
            description (str): Task description (max 256 characters, printable ASCII only excluding newlines)
            status (bool): Completion status (False = incomplete, True = complete)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {task_id}")

        if not isinstance(description, str):
            raise ValueError(f"Description must be a string, got {type(description).__name__}")

        if len(description) == 0:
            raise ValueError("Description cannot be empty")

        if len(description) > 256:
            raise ValueError(f"Description exceeds maximum length of 256 characters: {len(description)}")

        # Validate character set - printable ASCII only excluding newlines
        if not all(32 <= ord(c) <= 126 for c in description):
            raise ValueError("Description contains invalid characters. Only printable ASCII characters (excluding newlines) are allowed.")

        self._id = task_id
        self._description = description.strip()
        self._status = status
        self._created_at = datetime.now()

    @property
    def id(self) -> int:
        """Get the task ID."""
        return self._id

    @property
    def description(self) -> str:
        """Get the task description."""
        return self._description

    @property
    def status(self) -> bool:
        """Get the task completion status."""
        return self._status

    @property
    def created_at(self) -> datetime:
        """Get the task creation timestamp."""
        return self._created_at

    @status.setter
    def status(self, value: bool):
        """Set the task completion status."""
        if not isinstance(value, bool):
            raise ValueError(f"Status must be a boolean value, got {type(value).__name__}")
        self._status = value

    def mark_complete(self):
        """Mark the task as complete."""
        self._status = True

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self._status = False

    def __str__(self) -> str:
        """String representation of the task."""
        status_str = "X" if self._status else "O"
        return f"[{status_str}] {self._id}. {self._description}"

    def __repr__(self) -> str:
        """Developer-friendly string representation of the task."""
        return f"Task(id={self._id}, description='{self._description}', status={self._status})"

    def to_dict(self) -> dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self._id,
            "description": self._description,
            "status": self._status,
            "created_at": self._created_at.isoformat()
        }

    def __eq__(self, other) -> bool:
        """Check equality with another Task object."""
        if not isinstance(other, Task):
            return False
        return (
            self._id == other._id and
            self._description == other._description and
            self._status == other._status
        )

    def __hash__(self) -> int:
        """Return hash value for the task."""
        return hash((self._id, self._description, self._status))