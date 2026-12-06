"""A sample class for main.py to inspect."""


class TaskManager:
    """Manages a single task with a title, owner, status, and priority."""

    def __init__(self, title, owner):
        # Attributes
        self.title = title
        self.owner = owner
        self.completed = False
        self.priority = 1
        self.notes = []

    # ----- Action methods -----
    def mark_complete(self):
        """Mark the task as completed."""
        self.completed = True
        print(f"Task '{self.title}' marked as complete.")

    def set_priority(self, level):
        """Set the priority level (1 = low, 2 = medium, 3 = high)."""
        if level not in (1, 2, 3):
            raise ValueError("Priority must be 1, 2, or 3.")
        self.priority = level
        print(f"Priority set to {level}.")

    def add_note(self, note):
        """Add a text note to the task."""
        self.notes.append(note)
        print(f"Note added: {note}")

    # ----- show_ methods (discovered automatically by main.py) -----
    def show_summary(self):
        """Display the task title and owner."""
        print(f"Task: {self.title} | Owner: {self.owner}")

    def show_status(self):
        """Display completion status and priority."""
        status = "Complete" if self.completed else "Not complete"
        print(f"Status: {status} | Priority: {self.priority}")

    def show_notes(self):
        """Display all notes."""
        if not self.notes:
            print("No notes yet.")
        for i, note in enumerate(self.notes, start=1):
            print(f"  {i}. {note}")
