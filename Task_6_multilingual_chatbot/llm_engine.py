import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def get_response(prompt, lang="en"):
    system_prompt = f"""
You are a helpful AI assistant.

Always respond in the language with code '{lang}'.
Make your responses natural, polite, and culturally appropriate.

"""

    final_prompt = system_prompt + "\n\n" + prompt

    response = model.generate_content(final_prompt)

    return response.text