import urllib.error

import chat
from friday import handle


ANSWER = "Hello from the pretend model."


def fake_send(request):
    return {
        "choices": [
            {"message": {"role": "assistant", "content": ANSWER}}
        ]
    }


def test_chat_returns_answer_and_keeps_history():
    history = []
    assert chat.chat_turn(history, "Hi", fake_send) == ANSWER
    assert history == [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": ANSWER},
    ]


def test_chat_sends_whole_conversation_each_turn():
    sent = []

    def counting_send(request):
        sent.append(request["messages"].copy())
        return fake_send(request)

    history = []
    chat.chat_turn(history, "My name is Sam.", counting_send)
    chat.chat_turn(history, "What is my name?", counting_send)

    assert [len(messages) for messages in sent] == [1, 3]
    assert sent[1] == history[:3]


def test_connection_failure_removes_unanswered_message():
    def failing_send(request):
        raise urllib.error.URLError("Connection refused")

    history = []
    reply = chat.chat_turn(history, "Hello", failing_send)

    assert "Connection refused" in reply
    assert history == []


def test_http_429_is_reported_and_removes_unanswered_message():
    def refusing_send(request):
        raise urllib.error.HTTPError(
            "http://model.example", 429, "Too Many Requests", {}, None
        )

    history = []
    reply = chat.chat_turn(history, "Hello", refusing_send)

    assert "429" in reply
    assert history == []


def test_friday_chat_command_uses_chat_history(monkeypatch):
    monkeypatch.setattr(chat, "send_to_model", fake_send)
    monkeypatch.setattr(chat, "HISTORY", [])

    assert handle(["buy milk"], "chat hello") == ANSWER
    assert chat.HISTORY == [
        {"role": "user", "content": "hello"},
        {"role": "assistant", "content": ANSWER},
    ]
