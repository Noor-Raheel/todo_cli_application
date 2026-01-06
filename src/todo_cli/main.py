from .task_list import TaskList
from .cli_interface import CLIInterface


def main():
    """
    Main entry point for the Todo CLI application.
    Initializes the task list and CLI interface, then runs the application.
    """
    task_list = TaskList()
    cli = CLIInterface(task_list)
    cli.run()


if __name__ == "__main__":
    main()