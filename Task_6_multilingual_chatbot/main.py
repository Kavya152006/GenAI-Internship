from updater.scanner import scan_new_documents
from updater.updater import update_knowledge_base
from chatbot import ask_chatbot

# Check for new documents
new_files = scan_new_documents()

if new_files:
    print("\n📂 New documents detected!")

    for file in new_files:
        print(f" - {file}")

    print("\n🔄 Updating knowledge base...\n")
    update_knowledge_base()

else:
    print("✅ Knowledge base is up-to-date.")

print("\n===========================================")
print("🌍 Multilingual Dynamic RAG Chatbot")
print("===========================================")
print("Supported Languages:")
print("• English")
print("• Hindi")
print("• Telugu")
print("• Tamil")
print("\nType 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("\n👋 Thank you for using the chatbot!")
        break

    answer = ask_chatbot(question)

    print("\nBot:")
    print(answer)
    print("\n" + "=" * 60 + "\n")