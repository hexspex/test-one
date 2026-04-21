"""JSON-based task storage."""

import json
import os
from typing import Optional

from taskman.models import Task


DEFAULT_DATA_FILE = os.path.join(
    os.path.dirname(__file__), "..", "data", "tasks.json"
)


class TaskStore:
    def __init__(self, filepath: str = DEFAULT_DATA_FILE):
        self.filepath = os.path.abspath(filepath)
        self._tasks: list[Task] = []
        self._next_id: int = 1
        self._load()

    def _load(self) -> None:
        """Load tasks from disk."""
        if not os.path.exists(self.filepath):
            return
        with open(self.filepath, "r") as f:
            data = json.load(f)
        self._tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        self._next_id = data.get("next_id", 1)

    def save(self) -> None:
        """Persist tasks to disk."""
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump(
                {
                    "next_id": self._next_id,
                    "tasks": [t.to_dict() for t in self._tasks],
                },
                f,
                indent=2,
            )

    def add(self, task: Task) -> Task:
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        self.save()
        return task

    def get_all(self) -> list[Task]:
        return list(self._tasks)

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return next((t for t in self._tasks if t.id == task_id), None)

    def update(self, task: Task) -> bool:
        for i, t in enumerate(self._tasks):
            if t.id == task.id:
                self._tasks[i] = task
                self.save()
                return True
        return False

    def delete(self, task_id: int) -> bool:
        before = len(self._tasks)
        self._tasks = [t for t in self._tasks if t.id != task_id]
        if len(self._tasks) < before:
            self.save()
            return True
        return False

    def filter_by_status(self, status: str) -> list[Task]:
        return [t for t in self._tasks if t.status.value == status]

    def filter_by_tag(self, tag: str) -> list[Task]:
        return [t for t in self._tasks if tag in t.tags]
