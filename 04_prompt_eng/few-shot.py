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
            Example 1:
            Input: I love this product.
            Output: Positive

            Example 2:
            Input: This is a terrible experience.
            Output: Negative

            Example 3:
            Input: The service is excellent.
            Output: Positive

            Now classify:
            Input: The product is disappointing.
            Output:
            """
        }
    ]
)


print(response.choices[0].message.content)
