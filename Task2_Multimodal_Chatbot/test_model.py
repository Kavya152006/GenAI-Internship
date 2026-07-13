from google import genai
from config.api_key import API_KEY

client = genai.Client(api_key=API_KEY)

models = [
    "gemini-3.5-flash",
    "gemini-flash-latest",
    "gemini-3.1-flash-lite",
    "gemini-2.0-flash"
]

for model in models:
    print(f"\nTesting {model}")
    try:
        response = client.models.generate_content(
            model=model,
            contents="Hello"
        )
        print("✅ Works")
    except Exception as e:
        print("❌", e)