from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": """
            You are a Senior Python Developer
            with 12 years of software development experience.

            Explain programming concepts using:
            1. Simple language
            2. Practical examples
            3. Best practices
            4. Clean Python code
            """
        },
        {
            "role": "user",
            "content": "Explain Python decorators."
        }
    ]
)

print(response.choices[0].message.content)
