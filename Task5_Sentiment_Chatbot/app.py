from chatbot.chatbot import chat

print("=" * 50)
print("      Customer Support Sentiment Chatbot")
print("=" * 50)
print("Type 'exit' to quit.\n")

emoji = {
    "positive": "😊",
    "negative": "😔",
    "neutral": "😐"
}

while True:
    user_message = input("Customer: ")

    if user_message.lower() == "exit":
        print("\nBot: Thank you for chatting with us. Have a great day! 👋")
        break

    sentiment, response = chat(user_message)

    print("\n" + "=" * 50)
    print(f"Customer Message   : {user_message}")
    print(f"Detected Sentiment : {emoji[sentiment]} {sentiment.capitalize()}")
    print(f"Bot Response       : {response}")
    print("=" * 50)