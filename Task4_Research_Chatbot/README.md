# 📚 Research Paper Expert Chatbot

## Overview

The Research Paper Expert Chatbot is an AI-powered application that helps users explore Computer Science research papers from the arXiv dataset. It retrieves relevant papers using semantic search, answers research-related questions using an open-source LLM, and allows users to search papers by keywords through a Streamlit interface.

---

## Features

- Research paper question answering
- Semantic search using FAISS
- Computer Science arXiv dataset
- Paper keyword search
- Research paper explanation using Groq Llama 3.3
- Streamlit web interface
- Sentence Transformer embeddings

---

## Dataset

- **Dataset:** arXiv Scientific Papers
- **Source:** https://www.kaggle.com/datasets/Cornell-University/arxiv
- **Subset Used:** Computer Science Papers

---

## Technologies Used

- Python
- Streamlit
- FAISS
- Sentence Transformers
- HuggingFace
- Groq API (Llama 3.3)
- Pandas
- NumPy

---

## Project Structure

```
Task4_Research_Chatbot/
│
├── chatbot/
├── data_processing/
├── dataset/
├── embeddings/
├── llm/
├── retrieval/
├── utils/
├── vectorstore/
│
├── app.py
├── main.py
├── paper_search.py
├── summarizer.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

1. Clone the repository.

2. Create a virtual environment.

```
py -m venv venv
```

3. Activate the environment.

```
.\venv\Scripts\Activate
```

4. Install dependencies.

```
pip install -r requirements.txt
```

5. Add your Groq API key in a `.env` file.

```
GROQ_API_KEY=your_api_key_here
```

6. Run the Streamlit application.

```
streamlit run app.py
```

---

## Usage

- Ask questions related to Computer Science research.
- Search research papers using keywords.
- View relevant research papers retrieved from the vector database.

---

## Methodology

1. Download the arXiv dataset.
2. Filter Computer Science papers.
3. Generate embeddings using Sentence Transformers.
4. Store embeddings in FAISS.
5. Retrieve the most relevant papers.
6. Generate answers using the Groq Llama 3.3 model.
7. Display results through a Streamlit interface.

---

## Expected Outcome

- Interactive AI research assistant
- Fast semantic search over research papers
- Accurate answers based on retrieved documents
- Easy-to-use web interface for researchers and students

---

## Author

**Kavya Yasalapu**

Generative AI Internship Project