from PIL import Image
from google import genai

from config.api_key import API_KEY
from config.settings import VISION_MODEL

client = genai.Client(api_key=API_KEY)


def analyze_image(image_path):
    image = Image.open(image_path)

    response = client.models.generate_content(
        model=VISION_MODEL,
        contents=[
            "Describe this image in detail.",
            image,
        ],
    )

    return response.text