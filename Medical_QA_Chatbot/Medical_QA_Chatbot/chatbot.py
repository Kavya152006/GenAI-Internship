from retrieval.retriever import retrieve_answer
from utils.entity_recognition import recognize_entities

print("=" * 50)
print("Medical Q&A Chatbot")
print("Type 'exit' to quit.")
print("=" * 50)

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("\nThank you for using Medical Q&A Chatbot.")
        break

    entities = recognize_entities(question)

    print("\nDetected Medical Entities")

    for key, value in entities.items():
        if value:
            print(f"{key}: {', '.join(value)}")

    results = retrieve_answer(question)

    if len(results) > 0:
        print("\nAnswer:\n")
        print(results[0]["answer"])
    else:
        print("\nSorry, I couldn't find an answer.")