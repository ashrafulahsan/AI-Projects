from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

# Step 1: Generate a reasoning example automatically
example_question = """
A shop sells 5 products.
Each product costs 100 BDT.
What is the total price?
"""

example_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a mathematical tutor. "
                "Provide a brief, verifiable calculation "
                "and the final answer."
            )
        },
        {
            "role": "user",
            "content": example_question
        }
    ]
)

generated_example = example_response.choices[0].message.content

print("Generated Example:")
print(generated_example)


# Step 2: Use the generated example for a new question
new_question = """
A shop sells 8 products.
Each product costs 250 BDT.
What is the total price?
"""

final_response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a mathematical reasoning assistant."
        },
        {
            "role": "user",
            "content": f"""
            Follow the format of this example:

            {example_question}

            {generated_example}

            Now solve this new question:

            {new_question}

            Provide the calculation and final answer.
            """
        }
    ]
)

print("\nFinal Answer:")
print(final_response.choices[0].message.content)
