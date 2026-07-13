import os
import google.generativeai as genai
from dotenv import load_dotenv

from retrieval.retriever import get_retriever
from language_detector import detect_language
from translator import translate_text
from utils import analyze_sentiment

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def ask_chatbot(question):
    # Detect user language
    user_language = detect_language(question)
    print(f"Detected Language: {user_language}")

    # Analyze sentiment
    sentiment = analyze_sentiment(question)
    print(f"Detected Sentiment: {sentiment}")

    # Translate question to English if necessary
    if user_language != "en":
        english_question = translate_text(question, user_language, "en")
    else:
        english_question = question

    # Retrieve relevant documents
    retriever = get_retriever()
    docs = retriever.invoke(english_question)

    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt for Gemini
    prompt = f"""
You are a helpful multilingual AI assistant.

User Language: {user_language}
User Sentiment: {sentiment}

Instructions:
- Respond naturally and politely.
- Adapt your tone based on the user's sentiment.
- Use ONLY the provided context to answer.
- If the answer is not found in the context, politely say:
  "The requested information is not available in the knowledge base."
- Do not generate information that is not present in the context.
- Preserve technical terms (such as Signature File, FAISS, AI, ML) instead of unnecessarily translating them.

Context:
{context}

Question:
{english_question}

Answer:
"""

    response = model.generate_content(prompt)
    answer = response.text

    # Translate answer back to the user's language
    if user_language != "en":
        answer = translate_text(answer, "en", user_language)

    return answer