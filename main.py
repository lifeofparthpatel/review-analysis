import logging
from fastapi import FastAPI
from model import ReviewRequest
from service.analysis import analyze_reviews_pipeline

logging.basicConfig(level=logging.INFO)

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(request: ReviewRequest):
    logging.info(f"Received {len(request.reviews)} reviews")
    result = analyze_reviews_pipeline(request.reviews)
    logging.info("Analysis completed")
    return result
