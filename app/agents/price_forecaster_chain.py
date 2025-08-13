# app/agents/price_forecaster_chain.py
from app.celery_app import celery
from sklearn.linear_model import LinearRegression
import numpy as np

@celery.task(name="app.agents.price_forecaster_chain.forecast_price_and_trigger")
def forecast_price_and_trigger(symbol: str):
    """
    Price Forecaster Chain that automatically triggers the next agent in the chain
    - Forecasts price using your implementation
    - Automatically triggers Price Aggregator
    - Returns its own results
    """
    print(f"[🔗 CHAIN AGENT] Price Forecaster continuing chain reaction for {symbol}")
    
    # Step 1: Forecast price using YOUR implementation
    try:
        print(f"[🔗 CHAIN AGENT] Forecasting price for {symbol}")
        
        # Get price data for forecasting (we'll use the price fetcher's data)
        # For now, we'll create a simple price list for demonstration
        import yfinance as yf
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="30d")
        closing_prices = hist['Close'].tolist()
        
        if len(closing_prices) < 2:
            print(f"[🔗 CHAIN AGENT] Not enough price data for forecasting")
            price_forecast = {
                "symbol": symbol,
                "forecast": 250.0,
                "confidence": 0.5,
                "method": "chain_forecast_fallback",
                "error": "Insufficient data"
            }
        else:
            # Use YOUR implementation to forecast
            result = forecast_price(closing_prices)  # Your sklearn implementation
            
            if isinstance(result, dict) and "error" in result:
                # Handle error case
                price_forecast = {
                    "symbol": symbol,
                    "forecast": 250.0,
                    "confidence": 0.5,
                    "method": "chain_forecast_fallback",
                    "error": result["error"]
                }
            else:
                # Success case
                price_forecast = {
                    "symbol": symbol,
                    "forecast": round(float(result), 2),
                    "confidence": 0.8,
                    "method": "chain_forecast",
                    "data_points": len(closing_prices)
                }
        
        print(f"[🔗 CHAIN AGENT] Price Forecaster completed: {price_forecast}")
        
        # Step 2: AUTOMATICALLY TRIGGER next agent in chain
        print(f"[🔗 CHAIN TRIGGER] Price Forecaster → Price Aggregator")
        
        # Trigger price aggregation to complete the chain
        try:
            # Call the next task by name to avoid circular imports
            aggregator_task = celery.send_task("app.agents.price_aggregator_chain.aggregate_price_and_complete", args=[symbol])
            print(f"[🔗 CHAIN AGENT] Price Forecaster triggered Price Aggregator Chain")
            
            # The price aggregator chain is the final step in the chain
            print(f"[🔗 CHAIN AGENT] Chain continuing to final aggregation phase...")
            
        except Exception as e:
            print(f"[🔗 CHAIN AGENT] Error triggering price aggregator chain: {e}")
        
        # Return our results (chain continues independently)
        return {
            "data": price_forecast,
            "agent": "price_forecaster_chain",
            "chain_triggered": "price_aggregator",
            "status": "chain_propagated",
            "note": "Chain continuing to final aggregation phase"
        }
        
    except Exception as e:
        print(f"[🔗 CHAIN AGENT] Price Forecaster failed: {e}")
        return {
            "data": {},
            "agent": "price_forecaster_chain",
            "chain_triggered": "none",
            "status": "chain_failed",
            "error": str(e)
        }

# Keep your original implementation for internal use
def forecast_price(prices: list):
    print("[Price Forecaster] Forecasting next value...")
    if len(prices) < 2:
        return {"error": "Not enough data to forecast"}
    
    X = np.arange(len(prices)).reshape(-1, 1)
    y = np.array(prices)
    
    model = LinearRegression()
    model.fit(X, y)
    next_price = model.predict(np.array([[len(prices)]]))
    
    return float(next_price[0])
