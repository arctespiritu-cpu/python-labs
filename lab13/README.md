# Python Inspection Tool

**Module 7 Lab 13: Reflection and Introspection**
Author: Arct Jasper D. Espiritu

## Description
A console utility that inspects a custom `TaskManager` class (in `sample_class.py`) at runtime. It prints a structured report about the object, then uses the discovered information to run methods dynamically.

## Files
- `main.py`: the inspection tool and report
- `sample_class.py`: the `TaskManager` class being inspected (5 attributes, 6 methods)

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`
4. When asked for a method name, try `set_priority`, `add_note`, `mark_complete`, `show_status`, or `quit`.

## Inspection Techniques Used
- `type()`: gets the class name and type
- `dir()`: lists the available members
- `hasattr()`: checks whether a member exists
- `getattr()`: retrieves a member by name and calls methods
- `callable()`: separates methods from plain attributes
- `inspect.signature()`: shows method parameters
- `inspect.getsource()` and `inspect.getdoc()`: show source code and the class description

## Report Sections
Basic Information, Available Members, Dynamic Method Check, Signature Details, and two Reflection Demonstrations.

## Dynamic Behavior
1. **Auto-run:** the program searches the object for every method starting with `show_` and runs each one, without the names being hard-coded.
2. **Run by name:** the user types any method name. The program checks that it exists and is callable, reads its signature to see which arguments it needs, asks for them, and calls it with `getattr()`.

## Error Handling
- A method name that does not exist
- A member that is not callable (such as `title`)
- Blank or private names (starting with `_`) are rejected
- Invalid arguments (for example, a priority of 9) are caught and shown as a message
- Source code that cannot be retrieved is handled safely

## Reflection
**What did introspection help your program do?**
It let the program find methods, check their parameters, and call them without me writing a separate menu choice for each one. New `show_` methods added to the class would be found and run automatically.

**Where could this be useful in real applications?**
In plugin systems, command menus, testing tools, and apps that choose a class or method based on settings or user input, such as picking an export format.

**What was the most challenging part?**
Handling methods with different parameters. I had to read each signature, ask the user for the right number of values, and catch errors safely so the program would not crash.
