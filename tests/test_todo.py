from friday import handle
import sys
import os
import inspect
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..')))


def test_add():
    tasks = []
    assert "Added: buy milk" in handle(tasks, "add buy milk")


def test_list():
    tasks = ["task1"]
    assert "1. task1" in handle(tasks, "list")


def test_done():
    tasks = ["first", "task1", "last"]
    assert "Done: task1" in handle(tasks, "done 2")
    assert tasks == ["first", "last"]


def test_unknown_command_and_bounds():
    tasks = ["task1"]
    assert "Sorry" in handle(tasks, "frobnicate")
    assert "Sorry" in handle(tasks, "done 0")
    assert "Sorry" in handle(tasks, "done 99")
    assert tasks == ["task1"]


def test_handle_signature():
    assert list(inspect.signature(handle).parameters) == ["tasks", "line"]
