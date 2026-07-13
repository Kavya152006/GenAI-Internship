from models.gemini_text import generate_text
from models.gemini_vision import analyze_image
from models.image_generator import generate_image


def start_chatbot():
    while True:
        print("\n" + "=" * 50)
        print("      MULTI-MODAL CHATBOT")
        print("=" * 50)
        print("1. Chat with AI")
        print("2. Analyze Image")
        print("3. Generate Image")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            question = input("\nYou: ")

            try:
                answer = generate_text(question)
                print("\nBot:\n")
                print(answer)

            except Exception as e:
                print("Error:", e)

        elif choice == "2":
            image_path = input("\nEnter image path: ")

            try:
                result = analyze_image(image_path)
                print("\nGemini:\n")
                print(result)

            except Exception as e:
                print("Error:", e)

        elif choice == "3":
            prompt = input("\nEnter image prompt: ")

            try:
                image_path = generate_image(prompt)
                print("\nImage generated successfully!")
                print("Saved at:", image_path)

            except Exception as e:
                print("\nImage Generation Error:")
                print(e)

        elif choice == "4":
            print("\nThank you!")
            break

        else:
            print("\nInvalid Choice.")