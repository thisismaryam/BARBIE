# BARBIE Notes

**What BARBIE does today:**
BARBIE is a command-line assistant that greets the user, manages a to-do list, and uses a free LLM to chat while remembering past turns. 

**Plan and drawing changes:**
The plan matched the build. The drawing shows the flow between the terminal, friday.py, the LLM API, and the to-do list.

**Bug I hit and fixed:**
When the API failed (e.g., network error), the user's message stayed in the history, which would corrupt future chats. I fixed this by using `history.pop()` in the exception handler so the failed message is discarded.

**Free model used:**
$env:FRIDAY_URL = "https://api.groq.com/openai/v1/chat/completions"
$env:FRIDAY_MODEL = "openai/gpt-oss-120b"
$env:FRIDAY_API_KEY = "paste-your-key-here"
python friday.py

**What BARBIE should learn next:**
Saving the to-do list to a file so tasks aren't lost when the program closes.