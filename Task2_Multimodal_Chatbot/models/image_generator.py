import os
import requests
from urllib.parse import quote


def generate_image(prompt):
    os.makedirs("generated_images", exist_ok=True)

    image_url = f"https://image.pollinations.ai/prompt/{quote(prompt)}"

    response = requests.get(image_url)

    if response.status_code != 200:
        raise Exception("Failed to generate image.")

    image_path = "generated_images/generated_image.png"

    with open(image_path, "wb") as f:
        f.write(response.content)

    return image_path