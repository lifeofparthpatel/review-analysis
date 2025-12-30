from concurrent.futures import ThreadPoolExecutor
from service.summerization import summarize_reviews
from service.keywords import extract_keywords
from service.sentiment import predict_sentiment

executor = ThreadPoolExecutor(max_workers=3)

def analyze_reviews_pipeline(reviews: list[str]):
    combined_text = " ".join(reviews)

    sentiment_future = executor.submit(predict_sentiment, reviews)
    summary_future = executor.submit(summarize_reviews, combined_text)
    keywords_future = executor.submit(extract_keywords, combined_text)

    return {
        "sentiment": sentiment_future.result(),
        "summary": summary_future.result(),
        "keywords": keywords_future.result()
    }
