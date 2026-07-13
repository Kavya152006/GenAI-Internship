from google import genai
from config.api_key import API_KEY

client = genai.Client(api_key=API_KEY)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents="Generate an image of a cute robot reading a book in a library."
    )

    print(response)

except Exception as e:
    print("Error:", e)