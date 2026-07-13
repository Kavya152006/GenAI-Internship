import json
import random

# Load responses
with open("data/responses.json", "r") as file:
    responses = json.load(file)


def get_response(sentiment, user_message):
    message = user_message.lower()

    # Customer support specific responses
    if "order" in message or "delivery" in message:
        return "I understand your concern about your order. Could you please share your order ID so I can assist you?"

    elif "refund" in message:
        return "I'm sorry you're facing this issue. I can help with your refund request. Could you provide your order details?"

    elif "payment" in message:
        return "I'm sorry you're experiencing a payment issue. Could you tell me what error you're seeing?"

    elif "login" in message or "password" in message:
        return "I can help you with your login issue. Have you tried resetting your password?"

    elif "thank" in message:
        return "You're welcome! I'm happy I could help. 😊"

    elif "help" in message:
        return "Of course! Please describe your issue, and I'll do my best to assist you."

    # Default sentiment-based response
    return random.choice(responses[sentiment])