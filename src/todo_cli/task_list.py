from .task import Task
from typing import List, Optional
import re


class TaskList:
    """
    Manages a collection of Task objects with methods for adding, removing, updating, and querying tasks.
    Uses in-memory storage as per project constraints.
    """

    def __init__(self):
        """Initialize an empty task list."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the list.

        Args:
            description (str): The task description

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If the description is invalid
        """
        if not isinstance(description, str):
            raise ValueError(f"Description must be a string, got {type(description).__name__}")

        if len(description) == 0:
            raise ValueError("Error: Task description cannot be empty")

        if len(description) > 256:
            raise ValueError(f"Error: Task description exceeds maximum length of 256 characters")

        # Validate character set - printable ASCII only excluding newlines
        if not all(32 <= ord(c) <= 126 for c in description):
            raise ValueError("Error: Task description contains invalid characters. Only printable ASCII characters (excluding newlines) are allowed.")

        # Create the new task with the next available ID
        task = Task(self._next_id, description, False)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if not found

        Raises:
            ValueError: If the task_id is invalid
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Error: Invalid task ID: {task_id}")

        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description

        Returns:
            bool: True if the task was updated, False if not found

        Raises:
            ValueError: If the task_id or new_description is invalid
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Error: Invalid task ID: {task_id}")

        if not isinstance(new_description, str):
            raise ValueError(f"Error: Description must be a string, got {type(new_description).__name__}")

        if len(new_description) == 0:
            raise ValueError("Error: Task description cannot be empty")

        if len(new_description) > 256:
            raise ValueError(f"Error: Task description exceeds maximum length of 256 characters")

        # Validate character set - printable ASCII only excluding newlines
        if not all(32 <= ord(c) <= 126 for c in new_description):
            raise ValueError("Error: Task description contains invalid characters. Only printable ASCII characters (excluding newlines) are allowed.")

        for task in self._tasks:
            if task.id == task_id:
                task._description = new_description.strip()
                return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id (int): The ID of the task to mark complete

        Returns:
            bool: True if the task was marked complete, False if not found

        Raises:
            ValueError: If the task_id is invalid
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Error: Invalid task ID: {task_id}")

        for task in self._tasks:
            if task.id == task_id:
                task.mark_complete()
                return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): The ID of the task to mark incomplete

        Returns:
            bool: True if the task was marked incomplete, False if not found

        Raises:
            ValueError: If the task_id is invalid
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Error: Invalid task ID: {task_id}")

        for task in self._tasks:
            if task.id == task_id:
                task.mark_incomplete()
                return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task if found, None otherwise
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Error: Invalid task ID: {task_id}")

        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the list.

        Returns:
            List[Task]: A list of all tasks
        """
        return self._tasks.copy()

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            int: The next available task ID
        """
        return self._next_id

    def __len__(self) -> int:
        """Get the number of tasks in the list."""
        return len(self._tasks)

    def __iter__(self):
        """Make the TaskList iterable."""
        return iter(self._tasks)