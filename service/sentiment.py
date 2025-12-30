import logging
from transformers import pipeline

logging.info("Loading sentiment model...")

sentiment_model = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def predict_sentiment(texts: list[str]):
    return sentiment_model(texts)
