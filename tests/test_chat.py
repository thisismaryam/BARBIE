import chat as chat_mod
import sys
import os
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..')))


def test_chat_remembers(monkeypatch):
    history = []

    def fake_model(messages):
        return f"saw {len(messages)} msgs"

    monkeypatch.setattr(chat_mod, "send_to_model", fake_model)
    chat_mod.chat(history, "Hello")
    chat_mod.chat(history, "How are you?")
    assert len(history) == 4


def test_chat_failure_pops_message(monkeypatch):
    history = []

    def failing_model(messages):
        raise Exception("Connection refused")

    monkeypatch.setattr(chat_mod, "send_to_model", failing_model)
    response = chat_mod.chat(history, "Hello")
    assert "Chat failed" in response
    assert len(history) == 0
