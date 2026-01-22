from transformers import pipeline

# Force PyTorch to avoid Keras 3 issue
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    framework="pt"
)

def analyze_feedback(text):
    """
    Analyze student feedback using BERT
    Returns sentiment label, stars, and LMS speaking rating
    """

    result = sentiment_pipeline(text)[0]

    # Example label: "4 stars"
    stars = int(result["label"].split()[0])

    if stars <= 2:
        sentiment = "Negative"
        rating = "Poor"
    elif stars == 3:
        sentiment = "Neutral"
        rating = "Average"
    else:
        sentiment = "Positive"
        rating = "Good / Excellent"

    return sentiment, stars, rating
