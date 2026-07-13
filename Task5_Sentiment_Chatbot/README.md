# Sentiment Analysis Chatbot

## Problem Statement

Integrate sentiment analysis into a chatbot to detect and respond appropriately to customer emotions during interactions.

## Objective

The chatbot analyzes the user's message, detects whether the sentiment is Positive, Negative, or Neutral, and generates an appropriate response.

## Features

- Detects Positive, Negative, and Neutral sentiments
- Generates emotion-aware responses
- Console-based chatbot
- Modular Python project
- Uses NLTK VADER Sentiment Analyzer

## Technologies Used

- Python 3.12
- NLTK
- VADER Sentiment Analyzer
- JSON

## Project Structure

```
Task5_Sentiment_Chatbot/
│
├── chatbot/
│   ├── chatbot.py
│   ├── sentiment.py
│   ├── response.py
│   └── __init__.py
│
├── data/
│   └── responses.json
│
├── screenshots/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Create a virtual environment

```
py -m venv venv
```

2. Activate the virtual environment

```
.\venv\Scripts\activate
```

3. Install dependencies

```
pip install -r requirements.txt
```

4. Run the chatbot

```
py app.py
```

## Sample Output

```
You: I am very happy today.

Sentiment: 😊 Positive

Bot: That's wonderful to hear!

---------------------------------------

You: I am disappointed.

Sentiment: 😔 Negative

Bot: I'm sorry you're experiencing this. Let me help you.
```

## Future Improvements

- Support multilingual sentiment analysis
- Integrate with a web interface
- Use Transformer-based sentiment models for higher accuracy

## Author

Kavya Yasalapu