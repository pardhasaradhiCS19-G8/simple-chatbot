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
            Act as a data extraction assistant. Extract the name, date, and amount from the given unstructured message and return the information in JSON format.

**Instructions:**
- Extract only the name, date, and amount.
- Convert the date into YYYY-MM-DD format.
- Return the amount as a number without currency symbols.
- If any information is missing, return null.
- Do not include additional explanations.
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())