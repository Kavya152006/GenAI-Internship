# Dynamic RAG Chatbot with Automatic Knowledge Base Expansion

## Problem Statement

Implement a system for dynamically expanding the chatbot's knowledge base. Create a mechanism to periodically update the vector database with new information from specified sources.

Expected Outcome:
A chatbot that can automatically incorporate new information into its responses over time.

---

## Project Description

This project is a console-based Retrieval-Augmented Generation (RAG) chatbot that automatically detects newly added PDF documents, updates the FAISS vector database, and answers user questions using Google Gemini API.

Whenever a new PDF is placed inside the **documents** folder, the chatbot automatically:

- Detects the new document
- Loads and processes the document
- Splits the text into chunks
- Creates embeddings
- Updates the FAISS vector database
- Uses the updated knowledge while answering user queries

No manual database rebuilding is required.

---

## Features

- Dynamic Knowledge Base Expansion
- Automatic PDF Detection
- Automatic FAISS Vector Database Update
- Retrieval-Augmented Generation (RAG)
- Google Gemini API Integration
- Semantic Search using Sentence Transformers
- Console-based Chatbot
- Supports Multiple PDF Documents

---

## Technologies Used

- Python
- LangChain
- FAISS
- Sentence Transformers
- HuggingFace Embeddings
- Google Gemini API
- PyPDF
- Dotenv

---

## Project Structure

```
Task_1dynamic_rag_chatbot/

│── chatbot.py
│── main.py
│── requirements.txt
│── README.md
│── .env

├── documents/
├── database/
├── embeddings/
├── retrieval/
└── updater/
```

---

## Project Architecture

![Project Architecture](architecture.png)

## Workflow

1. Add PDF documents into the **documents** folder.
2. Run the application.
3. The system detects newly added PDFs.
4. Documents are loaded and split into chunks.
5. Embeddings are generated.
6. FAISS vector database is updated.
7. User asks questions.
8. Relevant document chunks are retrieved.
9. Gemini generates the final response.
10. Answer is displayed in the terminal.

---

## Installation

Clone the repository

```bash
git clone <your-github-repository-link>
```

Move into the project

```bash
cd Task_1dynamic_rag_chatbot
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
.\venv\Scripts\Activate.ps1
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the project

```bash
python main.py
```

---

## Sample Output

```
Knowledge base is up-to-date.

========== Dynamic RAG Chatbot ==========

Ask a question:

What is Python?

Answer:

Python is an interpreted, high-level and general-purpose programming language.
```

---

## Future Improvements

- Support DOCX and TXT files
- Automatic folder monitoring
- Web Interface using Streamlit
- Chat History
- Multi-language Support

---

## Author

Kavya Yasalapu