# app/agents/reddit_fetcher_chain.py
import time
from app.celery_app import celery
from app.utils.reddit_client import fetch_posts

@celery.task(name="app.agents.reddit_fetcher_chain.fetch_reddit_posts_and_trigger")
def fetch_reddit_posts_and_trigger(symbol: str, limit: int = 25):
    """
    Reddit Fetcher that automatically triggers the next agent in the chain
    - Fetches Reddit posts using your implementation
    - Automatically triggers MarketAux fetcher
    - Returns its own results
    """
    print(f"[🔗 CHAIN AGENT] Reddit Fetcher starting chain reaction for {symbol}")
    
    # Step 1: Fetch Reddit posts using YOUR implementation
    posts = fetch_posts(symbol, limit)  # Your reddit client implementation
    print(f"[🔗 CHAIN AGENT] Reddit Fetcher completed: {len(posts)} posts")
    
    # Step 2: Store Reddit posts for later use by semantic analyzer
    try:
        import json
        
        # Store Reddit posts in Redis with a unique key
        reddit_data_key = f"reddit_posts_{symbol}_{int(time.time())}"
        try:
            celery.backend.set(reddit_data_key, json.dumps(posts))
            print(f"[🔗 CHAIN AGENT] Stored Reddit posts in Redis with key: {reddit_data_key}")
        except Exception as e:
            print(f"[🔗 CHAIN AGENT] Warning: Could not store in Redis: {e}")
            reddit_data_key = None
        
    except Exception as e:
        print(f"[🔗 CHAIN AGENT] Warning: Could not store Reddit posts: {e}")
        reddit_data_key = None
    
    # Step 3: AUTOMATICALLY TRIGGER next agent in chain
    print(f"[🔗 CHAIN TRIGGER] Reddit Fetcher → MarketAux Fetcher Chain")
    # Call the next task by name to avoid circular imports
    marketaux_task = celery.send_task("app.agents.marketaux_fetcher_chain.fetch_marketaux_news_and_trigger", args=[symbol, 50, reddit_data_key])
    
    # Step 4: MarketAux Chain will automatically trigger Price Fetcher Chain
    # We don't wait for it - let the chain continue autonomously
    
    print(f"[🔗 CHAIN AGENT] Reddit Fetcher triggered MarketAux Fetcher in chain")
    
    # Return our results (chain continues independently)
    return {
        "data": posts,
        "agent": "reddit_fetcher_chain",
        "chain_triggered": "marketaux_fetcher",
        "status": "chain_propagated"
    }


