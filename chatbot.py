import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ"))

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a patient python assistant. Answer the user's questions clearly and concisely.",
            },
            {"role": "user", "content": user_input},
        ],
        max_tokens=100,
        top_p=0.9,
        temperature=0.3,
    )
    print(resp.choices[0].message.content)