import json
import os
import urllib.error
import urllib.request


HISTORY = []


def user_message(text):
    return {"role": "user", "content": text}


def assistant_message(text):
    return {"role": "assistant", "content": text}


def make_request(history):
    return {
        "model": os.environ.get("FRIDAY_MODEL", "a-free-model"),
        "messages": history,
    }


def answer_text(reply):
    return reply["choices"][0]["message"]["content"]


def send_to_model(request):
    req = urllib.request.Request(
        os.environ.get(
            "FRIDAY_URL",
            "http://localhost:11434/v1/chat/completions",
        ),
        data=json.dumps(request).encode(),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "BARBIE/1.0",
            "Authorization": "Bearer " + os.environ.get("FRIDAY_API_KEY", "none"),
        },
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.loads(response.read())


def chat_turn(history, text, send):
    history.append(user_message(text))
    try:
        reply = send(make_request(history))
    except urllib.error.URLError as error:
        history.pop()
        return "FRIDAY couldn't reach the model: " + str(error)

    answer = answer_text(reply)
    history.append(assistant_message(answer))
    return answer


def ask(text):
    return chat_turn(HISTORY, text, send_to_model)
