import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(question, context):

    prompt = f"""
You are an expert Computer Science Research Assistant.

Use ONLY the research paper context below.

If the answer is not found in the context, clearly say:
"I couldn't find sufficient information in the retrieved research papers."

Research Paper Context:
{context}

Question:
{question}

Provide:
1. Clear explanation
2. Important points
3. Simple language
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content