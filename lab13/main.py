"""Module 7 Lab 13 - Python Inspection Tool (Reflection / Introspection)

Inspects a TaskManager object at runtime and uses the discovered
information to run methods dynamically.
"""
import inspect

from sample_class import TaskManager


# ---------- Helpers ----------
def section(title):
    print(f"\n=== {title} ===")


def convert(value):
    """Turn typed text into an int when possible, otherwise keep the text."""
    return int(value) if value.lstrip("-").isdigit() else value


# ---------- Report sections ----------
def basic_info(obj):
    section("Basic Information")
    print(f"Class name:  {type(obj).__name__}")                 # type()
    print(f"Type:        {type(obj)}")
    print(f"Description: {inspect.getdoc(type(obj))}")           # inspect


def available_members(obj):
    section("Available Members")
    names = [n for n in dir(obj) if not n.startswith("_")]       # dir()
    attributes = [n for n in names if not callable(getattr(obj, n))]
    methods = [n for n in names if callable(getattr(obj, n))]    # callable()
    print("Attributes:")
    for name in attributes:
        print(f"  - {name} = {getattr(obj, name)!r}")             # getattr()
    print("Methods:")
    for name in methods:
        print(f"  - {name}()")


def dynamic_method_check(obj):
    section("Dynamic Method Check")
    for name in ("mark_complete", "title", "delete_task"):
        if hasattr(obj, name):                                   # hasattr()
            kind = "callable" if callable(getattr(obj, name)) else "not callable"
            print(f"'{name}' exists ({kind})")
        else:
            print(f"'{name}' does not exist")


def signature_details(obj):
    section("Signature Details")
    for name in ("set_priority", "add_note", "show_summary"):
        method = getattr(obj, name)
        print(f"{name}{inspect.signature(method)}")              # inspect.signature
    # Source code (may not be available for every object)
    try:
        print("\nSource of set_priority:")
        print(inspect.getsource(type(obj).set_priority))         # inspect.getsource
    except (OSError, TypeError):
        print("Source code is not available for this object.")


# ---------- Reflection demonstrations ----------
def run_show_methods(obj):
    """Automatically find and run every method that starts with show_."""
    section("Reflection Demo 1: Auto-run show_ methods")
    for name in dir(obj):
        if name.startswith("show_") and callable(getattr(obj, name)):
            print(f"\nRunning {name}() ...")
            getattr(obj, name)()


def call_dynamic(obj):
    """Let the user type a method name, then call it using getattr()."""
    section("Reflection Demo 2: Call a method by name")
    print("Type a method name to run it (or 'quit' to finish).")
    while True:
        name = input("\nMethod name: ").strip()
        if name.lower() == "quit":
            break
        if not name or name.startswith("_"):
            print("Please enter a valid public method name.")
            continue
        if not hasattr(obj, name):
            print(f"Error: '{name}' does not exist.")
            continue
        member = getattr(obj, name)
        if not callable(member):
            print(f"Error: '{name}' is an attribute, not a method. Value: {member!r}")
            continue

        # Use the signature to find out which arguments to ask for
        args = []
        for param in inspect.signature(member).parameters:
            args.append(convert(input(f"  Enter value for '{param}': ").strip()))
        try:
            member(*args)
        except Exception as e:
            print(f"Error while running '{name}': {e}")


# ---------- Main program flow ----------
def main():
    task = TaskManager("Finish Lab 13", "Apirr")
    print("Python Inspection Tool")
    basic_info(task)
    available_members(task)
    dynamic_method_check(task)
    signature_details(task)
    run_show_methods(task)
    call_dynamic(task)
    print("\nInspection complete. Goodbye!")


if __name__ == "__main__":
    main()
