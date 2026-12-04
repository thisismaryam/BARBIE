# BARBIE Notes

**What BARBIE does today:**
BARBIE is a command-line assistant that greets the user, manages a to-do list, and uses a free LLM to chat while remembering past turns.

**Plan and drawing changes:**
The plan matched the build. The drawing shows the flow between the terminal, friday.py, the LLM API, and the to-do list.

**What surprised me:**
[write one sentence in your own words]

**Bug I hit and fixed:**
Chat requests to Groq failed with HTTP 403 Forbidden. I found it by running measure.py, and fixed it by adding a User-Agent header in chat.py.

**Free model used:**
openai/gpt-oss-120b on Groq, because it has a free tier and works with my code.

**Three-turn chat:**
```
> chat My name is Maryam and I love tea.
Nice to meet you, Maryam! 🍵 It’s great to hear you’re a tea lover. Do you have a favorite type?
(reply shortened)

> chat What is 2 plus 2?
2 + 2 = 4.

> chat What is my name and what do I love?
You told me that your name is **Maryam**, and you mentioned that you **love tea**. 🌸🍵
```

**What BARBIE should learn next:**
Saving the to-do list to a file so tasks aren't lost when the program closes.