import json
from app.celery_app import celery

def compute_sentiment_score(sentiments: list) -> float:
    print(f"    - Sentiments: {sentiments}")
    if not sentiments:
        return 0
    score = 0
    count = 0
    for item in sentiments:
        print(f"    - Item: {item}")
        if isinstance(item, dict):
            print(f"    - If has beeen passed")
            sent = item.get("sentiment", "").lower()
            if sent == "positive":
                score += 1
                count += 1
            elif sent == "negative":
                score -= 1
                count += 1
    return score / count if count > 0 else 0


@celery.task(name="app.agents.price_aggregator.aggregate_price")
def aggregate_price(forecast: float, reddit_sentiments, marketaux_sentiments):
    print("[Price Aggregator] Aggregating forecast with sentiment scores...")

    # Handle deserialization if necessary
    if isinstance(reddit_sentiments, str):
        try:
            reddit_sentiments = json.loads(reddit_sentiments)
        except json.JSONDecodeError:
            reddit_sentiments = []

    if isinstance(marketaux_sentiments, str):
        try:
            marketaux_sentiments = json.loads(marketaux_sentiments)
        except json.JSONDecodeError:
            marketaux_sentiments = []

    print(f"    - Reddit sentiments: {reddit_sentiments}")
    print(f"    - Marketaux sentiments: {marketaux_sentiments}")

    reddit_score = compute_sentiment_score(reddit_sentiments)
    marketaux_score = compute_sentiment_score(marketaux_sentiments)
    overall_sentiment = (reddit_score + marketaux_score) / 2

    adjustment_factor = 1 + (overall_sentiment * 0.02)  # ±2% influence
    final_price = forecast * adjustment_factor

    return {
        "base_forecast": round(forecast, 2),
        "reddit_score": reddit_score,
        "marketaux_score": marketaux_score,
        "adjusted_price": round(final_price, 2),
        "decision": "Buy" if overall_sentiment > 0.3 else "Sell" if overall_sentiment < -0.3 else "Hold"
    }
