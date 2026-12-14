"""Debugging demo: reproduces the ORIGINAL off-by-one bug.

Run:  python debug_demo.py
At the (Pdb) prompt try:
    p index                  -> what the user asked for
    p len(self.tasks)        -> how many tasks exist
    p self.tasks[index]      -> the task the BUGGY code will change (wrong one!)
    p self.tasks[index - 1]  -> the task it SHOULD change
    n                        -> next line
    c                        -> continue
"""
import logging

from main import TaskManager

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")


class BuggyTaskManager(TaskManager):
    """Same as TaskManager, but with the original bug put back in."""

    def complete_task(self, index):
        logging.debug("complete_task called with index=%s", index)
        breakpoint()  # pauses here and opens the pdb debugger
        task = self.tasks[index]          # BUG: should be self.tasks[index - 1]
        task["done"] = True
        return task


if __name__ == "__main__":
    manager = BuggyTaskManager("Demo", "Apirr")
    manager.add_task("First task")
    manager.add_task("Second task")
    manager.add_task("Third task")

    manager.complete_task(1)  # user wants to complete task number 1

    for number, task in enumerate(manager.tasks, start=1):
        print(f"Task {number}: done={task['done']}")

    try:
        assert manager.tasks[0]["done"], "Task 1 should be complete!"
    except AssertionError as e:
        print(f"\nBUG FOUND by assert: {e}")
        print("Task 2 was completed instead. Off-by-one error in complete_task().")
