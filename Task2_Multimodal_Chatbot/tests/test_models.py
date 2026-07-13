import google.generativeai as genai
from config.api_key import API_KEY

genai.configure(api_key=API_KEY)

print("Available Models:\n")

for model in genai.list_models():
    print(model.name)