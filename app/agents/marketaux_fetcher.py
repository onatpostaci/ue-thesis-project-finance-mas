# app/agents/marketaux_fetcher.py
import os
import requests
from app.celery_app import celery

MARKETAUX_API_KEY = os.getenv("MARKETAUX_API_KEY")
MARKETAUX_ENDPOINT = "https://api.marketaux.com/v1/news/all"

@celery.task(name="app.agents.marketaux_fetcher.fetch_marketaux_news")
def fetch_marketaux_news(symbol: str, limit: int = 50):
    params = {
        "symbols": symbol,
        "limit": limit,
        "api_token": MARKETAUX_API_KEY,
    }
    try:
        response = requests.get(MARKETAUX_ENDPOINT, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Normalize to Reddit-like format: {'title': ..., 'selftext': ...}
        posts = [{
            "title": article["title"][:80],
            "selftext": article["title"] + ". " + article.get("description", "")
        } for article in data.get("data", [])]

        print(f"[MarketAux Fetcher] Fetched {len(posts)} articles for {symbol}.")
        
        # Notify other fetchers about completion
        coordinate_fetching.delay(symbol, "marketaux", len(posts))
        
        return posts
    except Exception as e:
        print(f"[MarketAux Fetcher] Failed to fetch news: {e}")
        return []

@celery.task(name="app.agents.marketaux_fetcher.coordinate_fetching")
def coordinate_fetching(symbol: str, fetcher_type: str, data_count: int):
    """Coordinate with other fetchers in the decentralized group"""
    print(f"[MarketAux Fetcher] Coordinating with other fetchers for {symbol}")
    
    # Check if other fetchers need additional data
    if fetcher_type == "marketaux" and data_count < 5:
        print(f"[MarketAux Fetcher] Low data count ({data_count}), requesting backup from other fetchers")
        # Could trigger additional fetching strategies
    
    return {"fetcher": "marketaux", "status": "coordinated", "data_count": data_count}

