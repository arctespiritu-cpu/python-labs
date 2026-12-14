"""Unit tests for the TaskManager class in main.py.

Run from the project folder with:
    python -m unittest discover tests
"""
import os
import sys
import unittest

# Make sure main.py (one folder up) can be imported
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import TaskManager


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        """Create a fresh manager with 3 tasks before every test."""
        self.manager = TaskManager("Lab 15", "Apirr")
        self.manager.add_task("Write code")
        self.manager.add_task("Write tests")
        self.manager.add_task("Write README")

    # ----- Basic functionality -----
    def test_add_task_returns_task_count(self):
        self.assertEqual(self.manager.add_task("Submit lab"), 4)

    def test_complete_task_marks_correct_task(self):
        # This test catches the off-by-one bug (task 1 must be the FIRST task)
        self.manager.complete_task(1)
        self.assertTrue(self.manager.tasks[0]["done"])
        self.assertFalse(self.manager.tasks[1]["done"])

    def test_get_incomplete_tasks(self):
        self.manager.complete_task(2)
        titles = [t["title"] for t in self.manager.get_incomplete_tasks()]
        self.assertEqual(titles, ["Write code", "Write README"])

    def test_completion_percentage(self):
        self.manager.complete_task(1)
        self.assertEqual(self.manager.completion_percentage(), 33.3)

    # ----- Edge cases -----
    def test_completion_percentage_with_no_tasks(self):
        empty = TaskManager("Empty", "Apirr")
        self.assertEqual(empty.completion_percentage(), 0.0)

    def test_complete_last_task(self):
        self.manager.complete_task(3)
        self.assertTrue(self.manager.tasks[2]["done"])

    # ----- Error handling -----
    def test_add_blank_task_raises(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_complete_invalid_number_raises(self):
        with self.assertRaises(IndexError):
            self.manager.complete_task(0)
        with self.assertRaises(IndexError):
            self.manager.complete_task(99)

    def test_blank_title_or_owner_raises(self):
        with self.assertRaises(ValueError):
            TaskManager("", "Apirr")


if __name__ == "__main__":
    unittest.main()
