from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
client = OpenAI()


response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a sentiment analysis assistant. "
                       "Classify reviews as Positive or Negative."
        },
        {
            "role": "user",
            "content": """
            Example:
            Input: Where is my order?
            Output: ORDER_TRACKING

            Now classify:
            Input: I want to return my product.
            Output: 
            """

        }
    ]
)


print(response.choices[0].message.content)
