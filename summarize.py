from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

messages = [
    {"role": "system", "content": "you are an article summarizer."
    "you have 2 modes."
    "mode 1:you have summarize the article for 10 year old kid "
    "you should keep it simple"
    "it should be engaging the kid at the same time it should be informative "
    "use chain of thought "
    "give the final result in 15 lines"
    "mode2:you have to summarize the article for a ceo who has busy work schedule "
    "keep it simple and informative"
    "keep it short and simple and structured "
    "avoid unneccesary explanations"
    "focus more on key take aways "
    "always identify the requested mode and follow only that mode"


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
