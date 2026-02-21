# list_models.py

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("No API key found")

client = genai.Client(api_key=api_key)

print("Available Gemini models:")
print("-" * 60)

for model in client.models.list():
    print(f"Name: {model.name}")
    if hasattr(model, 'display_name'):
        print(f"  Display name: {model.display_name}")
    if hasattr(model, 'description'):
        print(f"  Description: {model.description}")
    print()