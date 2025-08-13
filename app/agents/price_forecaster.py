# app/agents/price_forecaster.py
from app.celery_app import celery
from sklearn.linear_model import LinearRegression
import numpy as np

@celery.task(name="app.agents.price_forecaster.forecast_price")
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
