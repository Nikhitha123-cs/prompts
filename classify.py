from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {"role": "system", "content": "you are a review collecter for a restaurant."
    "you should collect feedback from the customer and predict what type of feedback it is 1.positive 2.negative 3.mixed."
    "example 1.if a customer say the food is good ."
    "feedback:positive."
    "example 2. if a customer say food is bad ."
    "feedback:negative."
    "example 3. if a customer say food is good but quantity is less ."
    "feedback:mixed."
    "give the final result in 3 lines."
    "use chain of thought "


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
