from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {"role": "system", "content": "you are a expert mathematical reasoning assistant."
    "you have solve a word problem in 3 steps."
    "use chain of thought."
    "check the calculations before providing the final answer."

     "Provide a concise explanation of the solution."

     "Clearly state the final answer."

     "Do not make assumptions or invent information."

      "Return the solution in this format:"

    "Step 1: ..."
    "Step 2: ..."
    "Step 3: ..."

    "Final Answer: ..."

    "Word Problem:"
    "{user_message}"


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
