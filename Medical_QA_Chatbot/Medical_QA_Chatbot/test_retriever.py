from retrieval.retriever import retrieve_answer

while True:
    question = input("\nAsk a medical question: ")

    if question.lower() == "exit":
        break

    answers = retrieve_answer(question)

    print("\nBest Match:\n")
    print("Question:", answers[0]["question"])
    print("\nAnswer:")
    print(answers[0]["answer"])