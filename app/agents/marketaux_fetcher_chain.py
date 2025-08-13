# app/agents/marketaux_fetcher_chain.py
import os
import requests
from app.celery_app import celery

MARKETAUX_API_KEY = os.getenv("MARKETAUX_API_KEY")
MARKETAUX_ENDPOINT = "https://api.marketaux.com/v1/news/all"

@celery.task(name="app.agents.marketaux_fetcher_chain.fetch_marketaux_news_and_trigger")
def fetch_marketaux_news_and_trigger(symbol: str, limit: int = 50, reddit_data_key: str = None):
    """
    MarketAux Fetcher that automatically triggers the next agent in the chain
    - Fetches MarketAux news using your implementation
    - Automatically triggers Price Fetcher
    - Returns its own results
    """
    print(f"[🔗 CHAIN AGENT] MarketAux Fetcher continuing chain reaction for {symbol}")
    
    # Step 1: Fetch MarketAux news using YOUR implementation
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

        print(f"[🔗 CHAIN AGENT] MarketAux Fetcher completed: {len(posts)} articles")
        
        # Step 2: AUTOMATICALLY TRIGGER next agent in chain
        print(f"[🔗 CHAIN TRIGGER] MarketAux Fetcher → Price Fetcher Chain")
        # Call the next task by name to avoid circular imports
        from app.celery_app import celery
        price_task = celery.send_task("app.agents.price_fetcher_chain.fetch_price_data_and_trigger", args=[symbol, 30, reddit_data_key])
        
        # Step 3: Price Fetcher Chain will automatically trigger analysis
        # We don't wait for it - let the chain continue autonomously
        
        print(f"[🔗 CHAIN AGENT] MarketAux Fetcher triggered Price Fetcher in chain")
        
        # Return our results (chain continues independently)
        return {
            "data": posts,
            "agent": "marketaux_fetcher_chain",
            "chain_triggered": "price_fetcher",
            "status": "chain_propagated"
        }
        
    except Exception as e:
        print(f"[🔗 CHAIN AGENT] MarketAux Fetcher failed: {e}")
        return {
            "data": [],
            "agent": "marketaux_fetcher_chain",
            "chain_triggered": "none",
            "status": "chain_failed",
            "error": str(e)
        }



