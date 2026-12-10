from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # loads GEMINI_API_KEY from .env
client = genai.Client()

stream = client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",  # fastest Gemini model
    contents="What is the capital of Japan? Answer in one sentence.",
    config=types.GenerateContentConfig(
        # minimal thinking = answers in ~1-2s instead of ~8s
        thinking_config=types.ThinkingConfig(thinking_level="minimal")
    ),
)
for chunk in stream:
    print(chunk.text or "", end="", flush=True)
print()
