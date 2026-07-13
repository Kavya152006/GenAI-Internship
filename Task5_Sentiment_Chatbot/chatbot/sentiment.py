from nltk.sentiment import SentimentIntensityAnalyzer

# Initialize VADER Sentiment Analyzer
sia = SentimentIntensityAnalyzer()

# Positive keywords
positive_keywords = [
    "happy", "love", "great", "excellent", "good",
    "amazing", "awesome", "thank", "thanks",
    "resolved", "fixed", "selected",
    "success", "satisfied", "appreciate",
    "fantastic", "perfect"
]

# Negative keywords
negative_keywords = [
    "sad", "angry", "hate", "bad", "terrible",
    "worst", "issue", "problem", "error",
    "delay", "late", "frustrated",
    "disappointed", "refund", "complaint",
    "failed", "broken", "damaged", "cancel"
]

# Neutral customer support queries
neutral_keywords = [
    "help",
    "working hours",
    "how",
    "what",
    "when",
    "where",
    "can you",
    "could you"
]


def detect_sentiment(text):
    """
    Detects whether the customer's message is
    Positive, Negative, or Neutral.
    """

    text_lower = text.lower()

    # Check neutral queries first
    for word in neutral_keywords:
        if word in text_lower:
            return "neutral"

    # Check positive keywords
    for word in positive_keywords:
        if word in text_lower:
            return "positive"

    # Check negative keywords
    for word in negative_keywords:
        if word in text_lower:
            return "negative"

    # Use VADER sentiment analysis if no keywords match
    scores = sia.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        return "positive"
    elif compound <= -0.05:
        return "negative"
    else:
        return "neutral"