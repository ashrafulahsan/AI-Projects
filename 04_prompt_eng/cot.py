from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful math tutor. "
                       "Provide a brief explanation of calculations "
                       "and the final answer."
        },
        {
            "role": "user",
            "content": """
            A shop sells 10 products.
            Each product costs 200 BDT.
            The shop offers a 10% discount.

            Solve this problem step by step.
            Provide a brief explanation and final answer.
            """
        }
    ]
)

print(response.choices[0].message.content)
