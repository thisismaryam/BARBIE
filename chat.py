import os


def send_to_model(messages):
    import requests

    key = os.environ.get("GROQ_API_KEY")
    if not key:
        raise RuntimeError("GROQ_API_KEY is not set. See README.")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}"},
        json={
            "model": "llama-3.1-8b-instant",
            "messages": messages,
        },
        timeout=20,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def chat(history, message):
    user_message = {"role": "user", "content": message}
    history.append(user_message)
    try:
        answer = send_to_model(history)
        history.append({"role": "assistant", "content": answer})
    except Exception as error:
        history.pop()
        return f"Chat failed: {error}"
    return answer
