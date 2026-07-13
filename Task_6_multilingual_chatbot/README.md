# 🌍 Multilingual Dynamic RAG Chatbot

## 📌 Problem Statement

Extend the existing chatbot to support at least three additional languages beyond its original language. The chatbot should automatically detect the user's language, switch between languages seamlessly, and provide culturally appropriate responses. Additionally, implement advanced language processing features to enhance the chatbot's understanding and generation capabilities.

---

## 📖 Project Overview

This project extends the Dynamic RAG Chatbot developed during training by adding multilingual capabilities.

The chatbot automatically detects the user's language, translates the query into English (if required), retrieves relevant information from the knowledge base using Retrieval-Augmented Generation (RAG), generates responses using Google's Gemini model, and finally translates the response back into the user's original language.

The application runs entirely in the console.

---

## 🚀 Features

- Dynamic RAG (Retrieval-Augmented Generation)
- Automatic Language Detection
- English Support
- Hindi Support
- Telugu Support
- Tamil Support
- Automatic Translation
- Google Gemini 2.5 Flash API
- FAISS Vector Database
- Sentence Transformer Embeddings
- Sentiment Analysis
- Dynamic Knowledge Base Updating
- Console-based Chatbot

---

## 🛠 Technologies Used

- Python
- Google Gemini API
- LangChain
- FAISS
- HuggingFace Embeddings
- Deep Translator
- LangDetect
- TextBlob
- Sentence Transformers

---

## 📂 Project Structure

```
Task_6_multilingual_chatbot/

│── database/
│── documents/
│── embeddings/
│── retrieval/
│── updater/

│── chatbot.py
│── language_detector.py
│── translator.py
│── llm_engine.py
│── utils.py
│── main.py

│── requirements.txt
│── README.md
│── .gitignore
```

---

## 🌐 Supported Languages

- English
- Hindi
- Telugu
- Tamil

---

## ▶️ How to Run

1. Clone the repository

```
git clone <repository-url>
```

2. Create virtual environment

```
python -m venv venv
```

3. Activate virtual environment

Windows

```
venv\Scripts\activate
```

4. Install dependencies

```
pip install -r requirements.txt
```

5. Add your Gemini API key inside `.env`

```
GOOGLE_API_KEY=YOUR_API_KEY
```

6. Run the application

```
python main.py
```

---

## 🧠 Advanced Language Processing Features

- Automatic Language Detection
- Sentiment Analysis
- Context-aware Retrieval
- Multilingual Response Generation

---

## Sample Outputs

### Startup

![Startup](screenshots/startup.png)

### English

![English](screenshots/english.png)

### Hindi

![Hindi](screenshots/hindi.png)

### Telugu

![Telugu](screenshots/telugu.png)

### Tamil

![Tamil](screenshots/tamil.png)



## 📈 Results

The chatbot successfully:

- Detects the user's language automatically.
- Supports four languages.
- Retrieves relevant information using RAG.
- Generates multilingual responses.
- Performs sentiment analysis.
- Updates the knowledge base dynamically.

---

## 🔮 Future Enhancements

- Voice Input
- Speech Output
- More Indian Languages
- Web Interface
- Conversation Memory

---

## 👩‍💻 Developed By

Kavya Yasalapu