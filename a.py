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
            Classify the given restaurant review as Positive, Negative, or Mixed using the following examples.

Example 1:
Input: "The food was delicious and the service was excellent."
Output: Positive

Example 2:
Input: "The food was tasteless and the staff were rude."
Output: Negative

Example 3:
Input: "The food was delicious, but the service was slow."
Output: Mixed

Now classify the following restaurant review.

Input: "The atmosphere was beautiful, but the food was expensive."

Return only the sentiment label.
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())