from updater.scanner import scan_new_documents
from updater.updater import update_knowledge_base
from chatbot import ask_chatbot

new_files = scan_new_documents()

if new_files:
    print("New documents detected!")

    for file in new_files:
        print(file)

    print("\nUpdating knowledge base...\n")

    update_knowledge_base()

else:
    print("Knowledge base is up-to-date.")

print("\n========== Dynamic RAG Chatbot ==========\n")

while True:

    question = input("Ask a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = ask_chatbot(question)

    print("\nAnswer:\n")
    print(answer)
    print("\n" + "=" * 60 + "\n")