from google import genai

from config.api_key import API_KEY
from config.settings import TEXT_MODEL

client = genai.Client(api_key=API_KEY)


def generate_text(prompt):
    response = client.models.generate_content(
        model=TEXT_MODEL,
        contents=prompt,
    )

    return response.text