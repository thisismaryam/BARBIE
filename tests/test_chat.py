from friday import chat
import sys
import os
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..')))


def test_chat_remembers():
    history = []

    def fake_model(msgs):
        return f"saw {len(msgs)} msgs"

    chat(history, "Hello", client=fake_model)
    chat(history, "How are you?", client=fake_model)
    assert len(history) == 4


def test_chat_failure_pops_message():
    history = []

    def failing_model(msgs):
        raise Exception("Connection refused")

    response = chat(history, "Hello", client=failing_model)
    assert "Chat failed" in response
    assert len(history) == 0
