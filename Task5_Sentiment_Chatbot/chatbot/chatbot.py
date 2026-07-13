from chatbot.sentiment import detect_sentiment
from chatbot.response import get_response


def chat(user_message):
    sentiment = detect_sentiment(user_message)
    response = get_response(sentiment, user_message)
    return sentiment, response