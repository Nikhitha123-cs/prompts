
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {
        "role": "system",
        "content": """
You are an expert text summarization assistant.

Your task is to summarize the given text.

Instructions:
- Read the entire text carefully.
- Identify the main points and important information.
- Remove unnecessary details and repetition.
- Write the summary in simple and understandable language.
- Keep the summary within 3 to 5 sentences.
- Do not add information that is not present in the original text.
"""
    }
]

while True:
    print('...', end='')
    userinput = input()

    messages.append({"role": "user", "content": userinput})

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0,
        top_p=0.9,
        max_tokens=200,
    )

    messages.append({"role": "assistant", "content": resp.choices[0].message.content})
    print(resp.choices[0].message.content)
