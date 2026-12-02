from chat import chat

_history = []

# ---------- logic (importable, testable, no stdin) ----------


def add_task(tasks, task):
    tasks.append(task)
    return f"Added: {task}"


def list_tasks(tasks):
    if not tasks:
        return "(no tasks)"
    return "\n".join(f"{i+1}. {t}" for i, t in enumerate(tasks))


def done_task(tasks, n_str):
    try:
        n = int(n_str)
    except ValueError:
        return f"Sorry, '{n_str}' is not a number."
    if not (1 <= n <= len(tasks)):
        return f"Sorry, there's no task numbered {n}."  # Fixed spacing here
    t = tasks[n-1]
    tasks[n-1] = f"{t} (done)"
    return f"Done: {t}"


def handle(tasks, line):
    parts = line.strip().split(maxsplit=1)
    if not parts:
        return ""
    cmd = parts[0]
    rest = parts[1] if len(parts) > 1 else ""

    if cmd == "add":
        return add_task(tasks, rest)
    if cmd == "list":
        return list_tasks(tasks)
    if cmd == "done":
        return done_task(tasks, rest)
    if cmd == "chat":
        return chat(_history, rest)
    if cmd == "quit":
        return None
    return f"Sorry, I don't know '{cmd}'. I can do: add, list, done, chat, quit."

# ---------- CLI ----------


def main():
    name = input("What's your name? ").strip() or "friend"
    print(f"Hello, {name}! Commands: add, list, done, chat, quit.")
    tasks = []
    while True:
        try:
            line = input("> ")
        except EOFError:
            print(f"Goodbye, {name}.")
            return
        out = handle(tasks, line)
        if out is None:
            print(f"Goodbye, {name}.")
            return
        if out:
            print(out)


if __name__ == "__main__":
    main()
