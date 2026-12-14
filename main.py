"""Module 8 Lab 15 - Task Manager with unit tests and debugging

A small command-line task manager. The TaskManager class is tested in
tests/test_main.py. Run with --debug to see logging.debug() output.
"""
import logging
import sys

logger = logging.getLogger(__name__)


class TaskManager:
    """Keeps a list of tasks for one owner."""

    def __init__(self, title, owner):
        if not title.strip() or not owner.strip():
            raise ValueError("Title and owner cannot be blank.")
        self.title = title.strip()
        self.owner = owner.strip()
        self.tasks = []  # each task is {"title": str, "done": bool}

    def add_task(self, title):
        """Add a task and return the new number of tasks."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be blank.")
        self.tasks.append({"title": title.strip(), "done": False})
        logger.debug("Added task %r (total tasks: %d)", title.strip(), len(self.tasks))
        return len(self.tasks)

    def complete_task(self, index):
        """Mark a task complete. 'index' is the 1-based number shown to the user."""
        if not isinstance(index, int) or not 1 <= index <= len(self.tasks):
            raise IndexError(f"Task number must be between 1 and {len(self.tasks)}.")
        logger.debug("complete_task called with index=%d", index)
        task = self.tasks[index - 1]  # FIXED: was self.tasks[index] (off-by-one bug)
        task["done"] = True
        assert task["done"] is True, "Task should be marked done"
        logger.debug("Marked complete: %r", task["title"])
        return task

    def get_incomplete_tasks(self):
        """Return all tasks that are not done."""
        return [t for t in self.tasks if not t["done"]]

    def get_completed_tasks(self):
        """Return all tasks that are done."""
        return [t for t in self.tasks if t["done"]]

    def completion_percentage(self):
        """Return the percent of tasks completed (0.0 if there are no tasks)."""
        if not self.tasks:
            return 0.0
        return round(len(self.get_completed_tasks()) / len(self.tasks) * 100, 1)


# ---------- Console helpers ----------
def print_tasks(tasks):
    if not tasks:
        print("No tasks to show.")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"  {number}. [{mark}] {task['title']}")


def get_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def main():
    # --debug turns on logging.debug() messages
    level = logging.DEBUG if "--debug" in sys.argv else logging.WARNING
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")

    print("=== Task Manager ===")
    manager = TaskManager(get_text("Task list title: "), get_text("Owner name: "))

    while True:
        print(f"\n--- {manager.title} ({manager.owner}) ---")
        print("1 = Add task")
        print("2 = Complete task")
        print("3 = View all tasks")
        print("4 = View incomplete tasks")
        print("5 = Show progress")
        print("6 = Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            count = manager.add_task(get_text("Task title: "))
            print(f"Task added. You now have {count} task(s).")
        elif choice == "2":
            print_tasks(manager.tasks)
            number = input("Enter the task number to complete: ").strip()
            if not number.isdigit():
                print("Please enter a valid number.")
                continue
            try:
                task = manager.complete_task(int(number))
                print(f"Completed: {task['title']}")
            except IndexError as e:
                print(f"Error: {e}")
        elif choice == "3":
            print_tasks(manager.tasks)
        elif choice == "4":
            print_tasks(manager.get_incomplete_tasks())
        elif choice == "5":
            print(f"Progress: {manager.completion_percentage()}% complete")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()
