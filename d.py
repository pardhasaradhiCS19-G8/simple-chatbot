import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ"))

user_input = input("Enter data: ")

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": """
            A shopkeeper buys 10 pens for ₹20 each and sells them for ₹30 each. He spends ₹50 on transportation. Calculate his final profit in three steps. Solve the problem five times and select the most common answer using majority voting.
            Example calculation:
- Step 1: Total cost = 10 × 20 = ₹200
- Step 2: Total selling price = 10 × 30 = ₹300
- Step 3: Profit = 300 − 200 − 50 = ₹50
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())