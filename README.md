# Todo CLI Application

A simple in-memory command-line todo application built with Python.

## Features

- Add new tasks with descriptions
- View all tasks with their completion status
- Mark tasks as complete or incomplete
- Delete tasks
- Update task descriptions
- In-memory storage (tasks are lost when application exits)

## Installation

1. Clone the repository
2. Install dependencies: `uv pip install -e .` (or `pip install -e .`)
3. The application can be run with the `todo` command

## Usage

Run the application:
```bash
todo
```

Once in the application, you can use the following commands:

- `add <description>` - Add a new task
- `list` or `ls` - List all tasks
- `complete <id>` or `done <id>` - Mark a task as complete
- `incomplete <id>` or `undone <id>` - Mark a task as incomplete
- `delete <id>` or `del <id>` - Delete a task
- `update <id> <new description>` - Update a task description
- `help` or `h` or `?` - Show help information
- `quit` or `exit` or `q` - Exit the application

## Example

```
todo> add Buy groceries
Added task: [○] 1. Buy groceries

todo> add Walk the dog
Added task: [○] 2. Walk the dog

todo> list
Your tasks:
  [○] 1. Buy groceries
  [○] 2. Walk the dog

todo> complete 1
Marked task as complete: [✓] 1. Buy groceries

todo> list
Your tasks:
  [✓] 1. Buy groceries
  [○] 2. Walk the dog

todo> quit
Goodbye!
```

## Constraints

- Task descriptions are limited to 256 characters
- Only printable ASCII characters (excluding newlines) are allowed in task descriptions
- Tasks are stored in memory only (not persisted to disk)
- Sequential numeric IDs starting from 1

## Development

To run tests:
```bash
pytest
```

To run the application in development mode:
```bash
python -m src.todo_cli.main
```