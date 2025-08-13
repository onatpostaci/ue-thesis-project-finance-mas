# app/agents/price_fetcher_chain.py
import yfinance as yf
from app.celery_app import celery

@celery.task(name="app.agents.price_fetcher_chain.fetch_price_data_and_trigger")
def fetch_price_data_and_trigger(symbol: str, days: int = 30, reddit_data_key: str = None):
    """
    Price Fetcher that automatically triggers the next agent in the chain
    - Fetches price data using your implementation
    - Automatically triggers Reddit Analysis
    - Returns its own results
    """
    print(f"[🔗 CHAIN AGENT] Price Fetcher continuing chain reaction for {symbol}")
    
    # Step 1: Fetch price data using YOUR implementation
    try:
        symbol = str(symbol).upper()  # ✅ Ensure it's a string
        print(f"[🔗 CHAIN AGENT] Fetching price data for {symbol} (last {days} days)...")

        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=f"{days}d")

        closing_prices = hist["Close"].dropna().tolist()
        print(f"[🔗 CHAIN AGENT] Price Fetcher completed: {len(closing_prices)} prices")
        
        # Step 2: AUTOMATICALLY TRIGGER next agent in chain
        print(f"[🔗 CHAIN TRIGGER] Price Fetcher → Reddit Sentiment Analysis")
        
        # Trigger sentiment analysis to continue the chain
        # Call the next task by name to avoid circular imports
        try:
            reddit_analysis_task = celery.send_task("app.agents.semantic_analyzer_chain.analyze_reddit_sentiment_and_trigger", args=["TSLA", reddit_data_key])
            print(f"[🔗 CHAIN AGENT] Price Fetcher triggered Reddit Sentiment Analysis Chain")
            
            # The analyzer chain will continue the chain by triggering price forecasting
            print(f"[🔗 CHAIN AGENT] Chain continuing to analysis phase...")
            
        except Exception as e:
            print(f"[🔗 CHAIN AGENT] Error triggering analysis chain: {e}")
        
        # Return our results (chain continues independently)
        return {
            "data": closing_prices,
            "agent": "price_fetcher_chain",
            "chain_triggered": "sentiment_analysis",
            "status": "chain_propagated",
            "note": "Chain ready for analysis phase - requires data coordination"
        }
        
    except Exception as e:
        print(f"[🔗 CHAIN AGENT] Price Fetcher failed: {e}")
        return {
            "data": [],
            "agent": "price_fetcher_chain",
            "chain_triggered": "none",
            "status": "chain_failed",
            "error": str(e)
        }

# Keep your original implementation for internal use
def fetch_price_data(symbol: str, days: int = 30):
    try:
        symbol = str(symbol).upper()  # ✅ Ensure it's a string
        print(f"[PriceFetcher] Fetching price data for {symbol} (last {days} days)...")

        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=f"{days}d")

        prices = hist["Close"].dropna().tolist()
        print(f"[PriceFetcher] Fetched {len(prices)} closing prices.")
        return prices

    except Exception as e:
        print(f"[PriceFetcher] Failed to fetch price data: {e}")
        return []