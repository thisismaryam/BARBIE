import time
import chat

times, fails = [], 0
for i in range(10):
    start = time.time()
    try:
        reply = chat.chat_turn([], "Say hello in one sentence.", chat.send_to_model)
        ok = not reply.startswith("FRIDAY couldn't")
    except Exception as error:
        reply, ok = str(error), False
    if ok:
        times.append(time.time() - start)
    else:
        fails += 1
        print("Failed:", reply)
    time.sleep(3)

if times:
    print("Average seconds:", round(sum(times) / len(times), 2))
print("Failures:", fails, "out of 10")