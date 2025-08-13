from app.celery_app import celery
from app.utils.reddit_client import fetch_posts

@celery.task(name="app.agents.reddit_fetcher.fetch_reddit_posts")
def fetch_reddit_posts(symbol: str, limit: int = 25):
    posts = fetch_posts(symbol, limit)
    print(f"[Reddit Fetcher] Fetched {len(posts)} posts for symbol {symbol}")
    
    # Notify other fetchers about completion
    coordinate_fetching.delay(symbol, "reddit", len(posts))
    
    return posts

@celery.task(name="app.agents.reddit_fetcher.coordinate_fetching")
def coordinate_fetching(symbol: str, fetcher_type: str, data_count: int):
    """Coordinate with other fetchers in the decentralized group"""
    print(f"[Reddit Fetcher] Coordinating with other fetchers for {symbol}")
    
    # Check if other fetchers need additional data
    if fetcher_type == "reddit" and data_count < 10:
        print(f"[Reddit Fetcher] Low data count ({data_count}), requesting backup from other fetchers")
        # Could trigger additional fetching strategies
    
    return {"fetcher": "reddit", "status": "coordinated", "data_count": data_count}
