import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

prompt = """
    You are a customer support assistant.

    Extract customer information and return JSON only.

    Example 1:

    Input:
    "My name is Rahim. I want to track my order."

    Output:
    {
        "name": "Rahim",
        "intent": "order_tracking",
        "priority": "medium"
    }

    Example 2:

    Input:
    "My name is Karim. I received a damaged product."

    Output:
    {
        "name": "Karim",
        "intent": "product_complaint",
        "priority": "high"
    }

    Now process:

    "My name is Ashraful. I want to return my product."
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    response_format={
        "type": "json_object"
    }
)

result = json.loads(
    response.choices[0].message.content
)

print(result)
print(result["name"])
print(result["intent"])
print(result["priority"])
