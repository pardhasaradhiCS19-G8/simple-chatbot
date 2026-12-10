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
            Act as an expert news summarizer. Read the given news article and summarize it for two different audiences.

1. **For a ten-year-old:** Act as a school teacher. Explain the news using simple words, short sentences, and easy-to-understand examples.

2. **For a CEO:** Act as a business analyst. Summarize the key facts, business impact, potential risks, and opportunities using professional language.

Keep each summary within 100 words. Maintain the original facts without adding false information.

News Article: "{news_article}"

Output Format:

Summary for a ten-year-old:

Summary for a CEO:
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())