"""Tests for TaskStore."""

import os
import pytest
from taskman.models import Task, Status
from taskman.storage import TaskStore


@pytest.fixture
def store(tmp_path):
    return TaskStore(filepath=str(tmp_path / "tasks.json"))


def test_add_task(store):
    t = store.add(Task(title="Hello"))
    assert t.id == 1
    assert len(store.get_all()) == 1


def test_ids_increment(store):
    t1 = store.add(Task(title="First"))
    t2 = store.add(Task(title="Second"))
    assert t2.id == t1.id + 1


def test_get_by_id(store):
    store.add(Task(title="Find me"))
    task = store.get_by_id(1)
    assert task is not None
    assert task.title == "Find me"


def test_get_by_id_missing(store):
    assert store.get_by_id(999) is None


def test_update_task(store):
    task = store.add(Task(title="Update me"))
    task.status = Status.DONE
    result = store.update(task)
    assert result is True
    assert store.get_by_id(task.id).status == Status.DONE


def test_delete_task(store):
    task = store.add(Task(title="Delete me"))
    deleted = store.delete(task.id)
    assert deleted is True
    assert store.get_by_id(task.id) is None


def test_delete_nonexistent(store):
    assert store.delete(999) is False


def test_filter_by_status(store):
    store.add(Task(title="Todo task"))
    done = Task(title="Done task")
    done.status = Status.DONE
    store.add(done)
    results = store.filter_by_status("done")
    assert len(results) == 1
    assert results[0].title == "Done task"


def test_filter_by_tag(store):
    store.add(Task(title="Tagged", tags=["urgent"]))
    store.add(Task(title="Not tagged"))
    results = store.filter_by_tag("urgent")
    assert len(results) == 1


def test_persistence(tmp_path):
    """Data should survive store reload."""
    path = str(tmp_path / "tasks.json")
    store1 = TaskStore(filepath=path)
    store1.add(Task(title="Persistent"))
    store2 = TaskStore(filepath=path)
    assert len(store2.get_all()) == 1
    assert store2.get_all()[0].title == "Persistent"
