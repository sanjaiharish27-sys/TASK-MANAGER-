
import argparse
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(DATA_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks, title, due_date=None):
    if due_date:
        datetime.strptime(due_date, "%Y-%m-%d")

    task_id = max(
        (task["id"] for task in tasks), default=0
    ) + 1

    task = {
        "id": task_id,
        "title": title,
        "status": "pending",
        "due_date": due_date
    }

    tasks.append(task)
    return task


def list_tasks(tasks, status=None, due_before=None):
    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due_before:
        datetime.strptime(due_before, "%Y-%m-%d")
        tasks = [
            t for t in tasks
            if t["due_date"] and t["due_date"] <= due_before
        ]

    return tasks


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            return True
    return False


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False


def main():
    parser = argparse.ArgumentParser(
        description="A simple CLI Task Manager"
    )

    subparsers = parser.add_subparsers(
        dest="command", required=True
    )

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("--due")

    list_parser = subparsers.add_parser("list")
    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )
    list_parser.add_argument("--due-before")

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("id", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()
    tasks = load_tasks()

    try:
        if args.command == "add":
            task = add_task(tasks, args.title, args.due)
            save_tasks(tasks)
            print(f"Task added: {task}")

        elif args.command == "list":
            filtered = list_tasks(
                tasks, args.status, args.due_before
            )

            if not filtered:
                print("No tasks found.")
            else:
                for task in filtered:
                    print(
                        f"{task['id']}. {task['title']} | "
                        f"{task['status']} | Due: {task['due_date']}"
                    )

        elif args.command == "complete":
            if complete_task(tasks, args.id):
                save_tasks(tasks)
                print("Task completed successfully!")
            else:
                print("Task not found.")

        elif args.command == "delete":
            if delete_task(tasks, args.id):
                save_tasks(tasks)
                print("Task deleted successfully!")
            else:
                print("Task not found.")

    except ValueError:
        parser.error("Invalid date. Use YYYY-MM-DD format.")


if __name__ == "__main__":
    main()
