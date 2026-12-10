
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {
        "role": "system",
        "content": """
You are an expert information extraction assistant.

Your task is to extract the following details from the given unstructured or messy text:

1. Name: Identify the person's name.
2. Date: Identify the date mentioned in the message.
3. Amount: Identify the monetary amount mentioned.

Instructions:
- Analyze the input carefully, even if it contains spelling mistakes, informal language, or unnecessary words.
- Extract only information explicitly mentioned in the text.
- Do not guess or invent missing information.
- If any information is missing, return null for that field.
- Convert the extracted information into valid JSON.
- Use exactly these three keys: name, date, and amount.
- Return only JSON without additional explanations or Markdown formatting.

Expected Output:
{
    "name": "extracted name",
    "date": "extracted date",
    "amount": 1500
}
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
