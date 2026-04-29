import json
import os
from datetime import datetime

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        content = f.read().strip()
        if not content:
            return []
        return json.loads(content)

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)
        
def add_task(tasks, title):
    if not title:
        print("Please provide a title. Usage: add <title>")
        return
    new_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": new_id,
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task #{new_id} added.")

def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for t in tasks:
        status = "✓" if t["done"] else "✗"
        print(f"[{status}] #{t['id']} - {t['title']}  ({t['created_at']})")
        
def complete_task(tasks, argument):
    if not argument.isdigit():
        print("Please provide a valid id. Usage: done <id>")
        return
    task_id = int(argument)
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Task #{task_id} marked as done.")
            return
    print(f"No task with id #{task_id}.")

def delete_task(tasks, argument):
    if not argument.isdigit():
        print("Please provide a valid id. Usage: delete <id>")
        return
    task_id = int(argument)
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            save_tasks(tasks)
            print(f"Task #{task_id} deleted.")
            return
    print(f"No task with id #{task_id}.")

def main():
    tasks = load_tasks()
    while True:
        print("\nType help for commands.")  
        line = input("tasks> ").strip()
        if not line:
            continue

        parts = line.split(" ", maxsplit=1)
        command = parts[0].lower()
        argument = parts[1] if len(parts) > 1 else ""
        
        if command in ("quit", "exit"):
            print("Bye!")
            break
        elif command == "help":
            print("Commands: add <title>, list, done <id>, delete <id>, help, quit")
        elif command == "add":
            add_task(tasks, argument)
        elif command == "list":
            list_tasks(tasks)
        elif command == "done":
            complete_task(tasks, argument)
        elif command == "delete":
            delete_task(tasks, argument)
        else:
            print(f"Unknown command: '{command}'. Type 'help' for options.")

if __name__ == "__main__":
    main()