# app_decentralized/agents/price_fetcher_decentralized.py
import time
import random
import yfinance as yf
from app_decentralized.celery_app_decentralized import celery

class DecentralizedPriceFetcher:
    """Decentralized Price Fetcher with peer discovery and coordination"""
    
    def __init__(self):
        self.agent_id = f"price_fetcher_{random.randint(1000, 9999)}"
        self.peers_discovered = set()
        self.coordination_data = {}
        self.last_discovery = 0
        self.discovery_interval = 30  # seconds
        
    def discover_peers(self):
        """Discover other fetcher agents in the network"""
        current_time = time.time()
        if current_time - self.last_discovery < self.discovery_interval:
            return list(self.peers_discovered)
        
        # Simulate peer discovery in decentralized network
        potential_peers = [
            "reddit_fetcher_1234",
            "marketaux_fetcher_5678", 
            "price_fetcher_9012"
        ]
        
        # Filter out self and add new peers
        for peer in potential_peers:
            if peer != self.agent_id and peer not in self.peers_discovered:
                self.peers_discovered.add(peer)
                print(f"[{self.agent_id}] Discovered peer: {peer}")
        
        self.last_discovery = current_time
        return list(self.peers_discovered)
    
    def coordinate_with_peers(self, symbol: str, data_count: int):
        """Coordinate with peer fetchers for optimal data collection"""
        peers = self.discover_peers()
        if not peers:
            return {"status": "no_peers", "agent": self.agent_id}
        
        # Share data collection strategy with peers
        strategy = {
            "symbol": symbol,
            "data_count": data_count,
            "agent_id": self.agent_id,
            "timestamp": time.time(),
            "strategy": "collaborative_price_fetching"
        }
        
        # Coordinate with peers for optimal data distribution
        coordination_result = {
            "agent": self.agent_id,
            "peers_coordinated": len(peers),
            "strategy_shared": strategy,
            "status": "coordinated"
        }
        
        print(f"[{self.agent_id}] Coordinated with {len(peers)} peers for {symbol}")
        return coordination_result

@celery.task(name="app_decentralized.agents.price_fetcher_decentralized.fetch_price_data")
def fetch_price_data(symbol: str, days: int = 30):
    """Main task for fetching price data with decentralized coordination"""
    fetcher = DecentralizedPriceFetcher()
    
    print(f"[{fetcher.agent_id}] Starting decentralized price fetching for {symbol}")
    
    # Discover peers before fetching
    peers = fetcher.discover_peers()
    print(f"[{fetcher.agent_id}] Found {len(peers)} peer fetchers")
    
    try:
        # Fetch price data
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=f"{days}d")
        
        # Extract closing prices
        closing_prices = hist['Close'].tolist()
        print(f"[{fetcher.agent_id}] Fetched {len(closing_prices)} closing prices for {symbol}")
        
        # Coordinate with peers after fetching
        coordination_result = fetcher.coordinate_with_peers(symbol, len(closing_prices))
        print(f"[{fetcher.agent_id}] Coordination result: {coordination_result['status']}")
        
        # Return both data and coordination info
        return {
            "data": closing_prices,
            "coordination": coordination_result,
            "agent_id": fetcher.agent_id,
            "timestamp": time.time()
        }
        
    except Exception as e:
        print(f"[{fetcher.agent_id}] Failed to fetch price data: {e}")
        return {
            "data": [],
            "coordination": {"status": "failed", "error": str(e)},
            "agent_id": fetcher.agent_id,
            "timestamp": time.time()
        }

@celery.task(name="app_decentralized.agents.price_fetcher_decentralized.discover_peers")
def discover_peers():
    """Task for discovering peer agents in the decentralized network"""
    fetcher = DecentralizedPriceFetcher()
    peers = fetcher.discover_peers()
    return {
        "agent_id": fetcher.agent_id,
        "peers_discovered": list(peers),
        "timestamp": time.time()
    }

@celery.task(name="app_decentralized.agents.price_fetcher_decentralized.coordinate_with_peers")
def coordinate_with_peers(symbol: str, data_count: int):
    """Task for coordinating with peer agents"""
    fetcher = DecentralizedPriceFetcher()
    return fetcher.coordinate_with_peers(symbol, data_count) 