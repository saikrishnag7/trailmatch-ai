import os
from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads .env into environment variables

# TODO 1: read GEMINI_API_KEY from the environment using os.getenv(...)
api_key = os.getenv("GEMINI_API_KEY")

# TODO 2: read GEMINI_MODEL the same way
model_name = os.getenv("GEMINI_MODEL")

if not api_key or not model_name:
    raise SystemExit("Missing GEMINI_API_KEY or GEMINI_MODEL in .env")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model=model_name,
    # TODO 3: ask it something short, e.g. "In one sentence, what is a clinical trial?"
    contents= "in one sentence what is university of south florida",
)

print(response.text)