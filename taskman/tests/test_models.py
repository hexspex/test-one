"""Tests for Task model."""

import pytest
from taskman.models import Task, Priority, Status


def test_task_defaults():
    t = Task(title="Buy milk")
    assert t.title == "Buy milk"
    assert t.priority == Priority.MEDIUM
    assert t.status == Status.TODO
    assert t.tags == []
    assert t.id is None


def test_task_to_dict():
    t = Task(title="Write tests", priority=Priority.HIGH, tags=["dev"])
    d = t.to_dict()
    assert d["title"] == "Write tests"
    assert d["priority"] == "high"
    assert d["tags"] == ["dev"]


def test_task_round_trip():
    original = Task(title="Deploy app", description="Push to prod", tags=["ops"])
    restored = Task.from_dict(original.to_dict())
    assert restored.title == original.title
    assert restored.description == original.description
    assert restored.tags == original.tags


def test_task_str_includes_title():
    t = Task(title="Fix bug", id=7)
    assert "Fix bug" in str(t)
    assert "7" in str(t)


def test_task_from_dict_missing_optional_fields():
    t = Task.from_dict({"title": "Minimal task"})
    assert t.description == ""
    assert t.priority == Priority.MEDIUM
    assert t.status == Status.TODO
