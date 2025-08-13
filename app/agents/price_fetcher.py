# app/agents/price_fetcher.py
from app.celery_app import celery
import yfinance as yf

@celery.task(name="app.agents.price_fetcher.fetch_price_data")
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