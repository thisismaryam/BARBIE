# BARBIE Notes

**What BARBIE does today:**
BARBIE is a command-line assistant that greets the user, manages a to-do list, and uses a free LLM to chat while remembering past turns. 

**Plan and drawing changes:**
The plan matched the build. The drawing shows the flow between the terminal, friday.py, the LLM API, and the to-do list.

**Bug I hit and fixed:**
When the API failed (e.g., network error), the user's message stayed in the history, which would corrupt future chats. I fixed this by using `history.pop()` in the exception handler so the failed message is discarded.

**Free model used:**
I used Groq (llama-3.1-8b-instant) because it has a fast, free tier and an OpenAI-compatible API.

**What BARBIE should learn next:**
Saving the to-do list to a file so tasks aren't lost when the program closes.