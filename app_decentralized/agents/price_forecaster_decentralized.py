# app_decentralized/agents/price_forecaster_decentralized.py
import time
import random
import numpy as np
from app_decentralized.celery_app_decentralized import celery

class DecentralizedPriceForecaster:
    """Decentralized Price Forecaster with peer collaboration and insight sharing"""
    
    def __init__(self):
        self.agent_id = f"price_forecaster_{random.randint(1000, 9999)}"
        self.peers_discovered = set()
        self.shared_insights = {}
        self.last_discovery = 0
        self.discovery_interval = 30  # seconds
        
    def discover_peers(self):
        """Discover other analyzer agents in the network"""
        current_time = time.time()
        if current_time - self.last_discovery < self.discovery_interval:
            return list(self.peers_discovered)
        
        # Simulate peer discovery in decentralized network
        potential_peers = [
            "semantic_analyzer_1234",
            "price_forecaster_5678", 
            "sentiment_analyzer_9012"
        ]
        
        # Filter out self and add new peers
        for peer in potential_peers:
            if peer != self.agent_id and peer not in self.peers_discovered:
                self.peers_discovered.add(peer)
                print(f"[{self.agent_id}] Discovered peer analyzer: {peer}")
        
        self.last_discovery = current_time
        return list(self.peers_discovered)
    
    def collaborate_with_peers(self, analysis_type: str, data_count: int, result_count: int):
        """Collaborate with peer analyzers for better analysis"""
        peers = self.discover_peers()
        if not peers:
            return {"status": "no_peers", "agent": self.agent_id}
        
        # Share analysis strategy and results with peers
        collaboration_data = {
            "analysis_type": analysis_type,
            "data_count": data_count,
            "result_count": result_count,
            "agent_id": self.agent_id,
            "timestamp": time.time(),
            "strategy": "collaborative_forecasting"
        }
        
        # Collaborate with peers for improved analysis
        collaboration_result = {
            "agent": self.agent_id,
            "peers_collaborated": len(peers),
            "collaboration_data": collaboration_data,
            "status": "collaborated"
        }
        
        print(f"[{self.agent_id}] Collaborated with {len(peers)} peer analyzers for {analysis_type}")
        return collaboration_result
    
    def share_insights(self, analysis_type: str, insights: dict):
        """Share analysis insights with peer analyzers"""
        peers = self.discover_peers()
        if not peers:
            return {"status": "no_peers", "agent": self.agent_id}
        
        # Share insights for collective learning
        insight_data = {
            "analysis_type": analysis_type,
            "insights": insights,
            "agent_id": self.agent_id,
            "timestamp": time.time(),
            "type": "forecasting_insights"
        }
        
        # Store shared insights
        self.shared_insights[analysis_type] = insight_data
        
        insight_result = {
            "agent": self.agent_id,
            "peers_shared": len(peers),
            "insights_shared": insight_data,
            "status": "insights_shared"
        }
        
        print(f"[{self.agent_id}] Shared insights with {len(peers)} peer analyzers")
        return insight_result

@celery.task(name="app_decentralized.agents.price_forecaster_decentralized.forecast_price")
def forecast_price(prices: list):
    """Main task for price forecasting with decentralized collaboration"""
    forecaster = DecentralizedPriceForecaster()
    
    print(f"[{forecaster.agent_id}] Starting decentralized price forecasting")
    
    # Discover peers before forecasting
    peers = forecaster.discover_peers()
    print(f"[{forecaster.agent_id}] Found {len(peers)} peer analyzers")
    
    try:
        # Perform price forecasting
        if len(prices) < 2:
            raise ValueError("Insufficient price data for forecasting")
        
        # Simple moving average based forecasting
        prices_array = np.array(prices)
        short_ma = np.mean(prices_array[-5:]) if len(prices) >= 5 else np.mean(prices_array)
        long_ma = np.mean(prices_array[-10:]) if len(prices) >= 10 else np.mean(prices_array)
        
        # Trend-based forecast
        trend = short_ma - long_ma
        forecast_value = short_ma + trend * 0.1  # Simple trend projection
        
        print(f"[{forecaster.agent_id}] Price forecasting completed: {forecast_value:.2f}")
        
        # Collaborate with peers after forecasting
        collaboration_result = forecaster.collaborate_with_peers("price_forecasting", len(prices), 1)
        print(f"[{forecaster.agent_id}] Collaboration result: {collaboration_result['status']}")
        
        # Share insights with peers
        insights = {
            "forecast_value": forecast_value,
            "trend_direction": "up" if trend > 0 else "down",
            "confidence_level": "medium",
            "data_quality": "good" if len(prices) > 10 else "limited"
        }
        insight_result = forecaster.share_insights("price_forecasting", insights)
        print(f"[{forecaster.agent_id}] Insight sharing result: {insight_result['status']}")
        
        # Return both forecast results and collaboration info
        return {
            "data": forecast_value,
            "collaboration": collaboration_result,
            "insights": insight_result,
            "agent_id": forecaster.agent_id,
            "timestamp": time.time()
        }
        
    except Exception as e:
        print(f"[{forecaster.agent_id}] Price forecasting failed: {e}")
        return {
            "data": None,
            "collaboration": {"status": "failed", "error": str(e)},
            "insights": {"status": "failed", "error": str(e)},
            "agent_id": forecaster.agent_id,
            "timestamp": time.time()
        }

@celery.task(name="app_decentralized.agents.price_forecaster_decentralized.collaborate_with_peers")
def collaborate_with_peers(analysis_type: str, data_count: int, result_count: int):
    """Task for collaborating with peer analyzers"""
    forecaster = DecentralizedPriceForecaster()
    return forecaster.collaborate_with_peers(analysis_type, data_count, result_count)

@celery.task(name="app_decentralized.agents.price_forecaster_decentralized.share_insights")
def share_insights(analysis_type: str, insights: dict):
    """Task for sharing insights with peer analyzers"""
    forecaster = DecentralizedPriceForecaster()
    return forecaster.share_insights(analysis_type, insights) 