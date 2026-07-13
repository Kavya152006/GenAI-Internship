# Multi-Modal Chatbot

## Overview
This project is a Multi-Modal Chatbot developed using Python and Google Gemini API. It supports text conversations, image analysis, and image generation through a simple command-line interface.

## Features
- 💬 AI Chat using Google Gemini
- 🖼️ Image Analysis using Google Gemini Vision
- 🎨 Image Generation using a free image generation API
- Simple command-line interface
- Modular project structure

## Technologies Used
- Python
- Google Gemini API
- Pillow
- Requests
- python-dotenv

## Project Structure

Task2_Multimodal_Chatbot/
│
├── chatbot/
├── config/
├── generated_images/
├── input_images/
├── models/
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation

1. Clone the repository.
2. Create a virtual environment.

```bash
python -m venv venv
```

3. Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies.

```bash
pip install -r requirements.txt
```

5. Add your API key in the `.env` file.

6. Run the project.

```bash
python main.py
```

## Menu

1. Chat with AI
2. Analyze Image
3. Generate Image
4. Exit

## Author
kavya Yasalapu