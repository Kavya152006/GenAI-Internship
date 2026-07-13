# Medical Q&A Chatbot

## Problem Statement

Develop an intelligent Medical Question Answering chatbot that retrieves the most relevant medical information from the MedQuAD dataset and answers user queries using semantic search.

---

## Expected Outcome

A console-based Medical Q&A chatbot capable of:

- Answering medical questions using the MedQuAD dataset
- Detecting medical entities such as diseases and symptoms
- Retrieving the most relevant answers using FAISS similarity search
- Providing fast and accurate responses

---

## Dataset

**MedQuAD Dataset**

The dataset contains more than 16,000 medical Question-Answer pairs collected from trusted medical sources including:

- NIH
- CDC
- Cancer.gov
- GARD
- MedlinePlus

---

## Features

- Medical Question Answering
- Medical Entity Recognition
- Semantic Search using FAISS
- Sentence Transformer Embeddings
- Fast Information Retrieval
- Console-based Interface

---

## Technologies Used

- Python
- FAISS
- Sentence Transformers
- MedQuAD Dataset
- spaCy
- Pickle

---

## Project Structure

```text
Medical_QA_Chatbot/

│── chatbot.py
│── test_retriever.py
│── requirements.txt
│── README.md
│── architecture.png

├── database/
├── embeddings/
├── retrieval/
├── utils/
├── MedQuAD/
└── data/
```

---

## Workflow

1. Load the MedQuAD dataset.
2. Generate sentence embeddings.
3. Store embeddings in the FAISS vector database.
4. User enters a medical question.
5. Detect medical entities.
6. Retrieve the most relevant answer.
7. Display the answer in the console.

---

## Installation

Create a virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
.\venv\Scripts\Activate.ps1
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the chatbot

```bash
python chatbot.py
```

---

## Sample Questions

- What is diabetes?
- What is hypertension?
- What is leukemia?
- Symptoms of asthma?
- What causes anemia?

---

## Future Improvements

- Streamlit Web Interface
- Voice Input
- Multi-language Support
- Medical Report Analysis

## User Interfaces

This project supports two interfaces:

### 1. Console Interface
Run the chatbot in terminal:

```bash
python chatbot.py

---

## Author

**Kavya Yasalapu**