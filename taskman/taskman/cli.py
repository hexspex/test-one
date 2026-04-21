"""Command-line interface for TaskMan."""

import argparse
import sys

from taskman.models import Priority, Status, Task
from taskman.storage import TaskStore
from taskman.utils import format_table, confirm_prompt


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="taskman",
        description="A simple CLI task manager",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # add
    add_p = sub.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")
    add_p.add_argument("-d", "--description", default="", help="Task description")
    add_p.add_argument(
        "-p", "--priority", choices=["low", "medium", "high"], default="medium"
    )
    add_p.add_argument("-t", "--tags", nargs="*", default=[], help="Tags for the task")

    # list
    list_p = sub.add_parser("list", help="List tasks")
    list_p.add_argument("--status", choices=["todo", "in_progress", "done"])
    list_p.add_argument("--tag", help="Filter by tag")

    # show
    show_p = sub.add_parser("show", help="Show task details")
    show_p.add_argument("id", type=int, help="Task ID")

    # update
    up_p = sub.add_parser("update", help="Update a task's status")
    up_p.add_argument("id", type=int)
    up_p.add_argument("status", choices=["todo", "in_progress", "done"])

    # delete
    del_p = sub.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int)
    del_p.add_argument("-y", "--yes", action="store_true", help="Skip confirmation")

    return parser


def run(args=None) -> int:
    parser = build_parser()
    ns = parser.parse_args(args)
    store = TaskStore()

    if ns.command == "add":
        task = Task(
            title=ns.title,
            description=ns.description,
            priority=Priority(ns.priority),
            tags=ns.tags,
        )
        added = store.add(task)
        print(f"✓ Added task #{added.id}: {added.title}")

    elif ns.command == "list":
        tasks = store.get_all()
        if ns.status:
            tasks = [t for t in tasks if t.status.value == ns.status]
        if ns.tag:
            tasks = [t for t in tasks if ns.tag in t.tags]
        if not tasks:
            print("No tasks found.")
        else:
            print(format_table(tasks))

    elif ns.command == "show":
        task = store.get_by_id(ns.id)
        if not task:
            print(f"Task #{ns.id} not found.", file=sys.stderr)
            return 1
        print(task)
        if task.description:
            print(f"    Description: {task.description}")

    elif ns.command == "update":
        task = store.get_by_id(ns.id)
        if not task:
            print(f"Task #{ns.id} not found.", file=sys.stderr)
            return 1
        task.status = Status(ns.status)
        store.update(task)
        print(f"✓ Task #{ns.id} status updated to '{ns.status}'")

    elif ns.command == "delete":
        task = store.get_by_id(ns.id)
        if not task:
            print(f"Task #{ns.id} not found.", file=sys.stderr)
            return 1
        if not ns.yes and not confirm_prompt(f"Delete task #{ns.id} '{task.title}'?"):
            print("Aborted.")
            return 0
        store.delete(ns.id)
        print(f"✓ Deleted task #{ns.id}")

    return 0


if __name__ == "__main__":
    sys.exit(run())
