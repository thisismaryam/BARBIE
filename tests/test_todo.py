from friday import handle
import sys
import os
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..')))


def test_add_list_done():
    tasks = []
    # Test add
    assert "Added: buy milk" in handle(tasks, [], "add buy milk")
    # Test list
    assert "1. buy milk" in handle(tasks, [], "list")
    # Test done
    assert "Done: buy milk" in handle(tasks, [], "done 1")
    assert "buy milk (done)" in tasks[0]


def test_done_out_of_bounds():
    tasks = ["task1"]
    # Test 0 and out of bounds
    assert "Sorry" in handle(tasks, [], "done 0")
    assert "Sorry" in handle(tasks, [], "done 99")
    assert "Sorry" in handle(tasks, [], "done abc")


def test_unknown_command():
    tasks = []
    assert "Sorry" in handle(tasks, [], "frobnicate")
