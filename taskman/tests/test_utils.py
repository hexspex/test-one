"""Tests for utility functions."""

from taskman.models import Task
from taskman.utils import format_table, truncate


def test_format_table_empty():
    assert format_table([]) == "(no tasks)"


def test_format_table_contains_title():
    t = Task(title="My Task", id=1)
    output = format_table([t])
    assert "My Task" in output


def test_truncate_short():
    assert truncate("hi", 10) == "hi"


def test_truncate_long():
    result = truncate("a" * 60, 50)
    assert len(result) == 50
    assert result.endswith("...")
