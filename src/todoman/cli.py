#!/usr/bin/env python3
import json
import os
import sys

TODO_FILE = os.path.expanduser("~/.todoman_todos.json")

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, 'r') as f:
        return json.load(f)

def save_todos(todos):
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

def add_todo(item):
    todos = load_todos()
    todos.append({"task": item, "done": False})
    save_todos(todos)
    print(f'Added: "{item}"')

def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos!")
        return
    for i, todo in enumerate(todos, 1):
        status = "x" if todo["done"] else " "
        print(f'{i}. [{status}] {todo["task"]}')

def complete_todo(index):
    todos = load_todos()
    if 1 <= index <= len(todos):
        todos[index-1]["done"] = True
        save_todos(todos)
        print(f'Completed: "{todos[index-1]["task"]}"')
    else:
        print("Invalid index")

def remove_todo(index):
    todos = load_todos()
    if 1 <= index <= len(todos):
        removed = todos.pop(index-1)
        save_todos(todos)
        print(f'Removed: "{removed["task"]}"')
    else:
        print("Invalid index")

def main():
    if len(sys.argv) < 2:
        print("Usage: todoman <command> [args]")
        print("Commands:")
        print("  add <task>          Add a new todo")
        print("  list                List all todos")
        print("  complete <index>    Mark a todo as complete")
        print("  remove <index>      Remove a todo")
        return

    command = sys.argv[1]
    if command == "add":
        if len(sys.argv) < 3:
            print("Please specify a task to add")
            return
        add_todo(" ".join(sys.argv[2:]))
    elif command == "list":
        list_todos()
    elif command == "complete":
        if len(sys.argv) < 3:
            print("Please specify an index to complete")
            return
        try:
            index = int(sys.argv[2])
            complete_todo(index)
        except ValueError:
            print("Index must be a number")
    elif command == "remove":
        if len(sys.argv) < 3:
            print("Please specify an index to remove")
            return
        try:
            index = int(sys.argv[2])
            remove_todo(index)
        except ValueError:
            print("Index must be a number")
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()