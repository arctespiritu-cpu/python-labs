# Task Manager: Testing and Debugging

**Module 8 Lab 15: Testing, Debugging, and Final Project Preparation**
Author: Arct Jasper D. Espiritu

## Description
A command-line task manager built around a `TaskManager` class. Users can add tasks, complete tasks, view all or incomplete tasks, and see their progress percentage. The class is covered by unit tests, and one intentional bug was found and fixed using debugging tools.

## Project Structure
```
module8_lab15_espiritu/
    main.py            TaskManager class and console menu
    debug_demo.py      reproduces the original bug with pdb
    README.md
    tests/
        test_main.py   unit tests
```

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this project folder.
3. Run the app: `python main.py`
4. Run the app with logging: `python main.py --debug`
5. Run the tests: `python -m unittest discover tests`
6. Run the bug demo: `python debug_demo.py` (see the pdb steps in the file)

## Testing Techniques Used
- `unittest.TestCase` with a `setUp()` method that creates a fresh object for every test
- 9 tests in three groups: basic functionality, edge cases, and error handling
- `assertEqual()`, `assertTrue()`, `assertFalse()`, and `assertRaises()`
- Tests run with `python -m unittest discover tests`

## Debugging Techniques Used
- **print():** traced the task list to see which task changed
- **assert:** `assert task["done"] is True` in `complete_task()`, plus an assert in `debug_demo.py` that exposed the wrong result
- **breakpoint() / pdb:** paused inside `complete_task()` and inspected `index` and `self.tasks`
- **logging.debug():** logs each call and result (turn on with `--debug`)

## The Intentional Bug and the Fix
**Bug:** an off-by-one error in `complete_task()`. The menu shows tasks numbered from 1, but the code used `self.tasks[index]` (counting from 0). Completing task 1 actually completed task 2, and completing the last task crashed with an IndexError.

**How I found it:**
1. A unit test (`test_complete_task_marks_correct_task`) failed.
2. `logging.debug()` showed `index=1` being passed in.
3. With `breakpoint()` I ran `p index`, `p self.tasks[index]`, and `p self.tasks[index - 1]`, which showed the code was changing the wrong task.

**Fix:** changed `self.tasks[index]` to `self.tasks[index - 1]`. All tests pass after the fix.

## Error Handling
- Blank title or owner raises `ValueError`
- Blank task title raises `ValueError`
- Task numbers out of range raise `IndexError`, caught in the menu and shown as a message
- Non-numeric menu input is rejected with a clear message

## Reflection
**What did testing help your program do?**
It proved the code works and caught the off-by-one bug right away. Now I can change the code and run the tests to make sure nothing else broke.

**What debugging technique was most useful?**
`breakpoint()` with pdb. Being able to pause inside the method and print the real values showed the mistake faster than adding print statements. Logging was a close second because it shows the program flow without stopping it.

**What part was most challenging?**
Writing tests that are small and independent, and choosing edge cases like an empty list and the last task. Learning the pdb commands also took some practice.

**How will you apply these skills to your final project?**
I will write tests for the core logic as I build it, add logging to track what the program is doing, and use breakpoint() when something behaves unexpectedly. I will also organize the project with a `tests/` folder and a clear README.
