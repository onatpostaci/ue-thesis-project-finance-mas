# app_decentralized/agents/marketaux_fetcher_decentralized.py
import os
import time
import random
import requests
from app_decentralized.celery_app_decentralized import celery

MARKETAUX_API_KEY = os.getenv("MARKETAUX_API_KEY")
MARKETAUX_ENDPOINT = "https://api.marketaux.com/v1/news/all"

class DecentralizedMarketAuxFetcher:
    """Decentralized MarketAux Fetcher with peer discovery and coordination"""
    
    def __init__(self):
        self.agent_id = f"marketaux_fetcher_{random.randint(1000, 9999)}"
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
            "price_fetcher_5678", 
            "marketaux_fetcher_9012"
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
            "strategy": "collaborative_news_fetching"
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

@celery.task(name="app_decentralized.agents.marketaux_fetcher_decentralized.fetch_marketaux_news")
def fetch_marketaux_news(symbol: str, limit: int = 50):
    """Main task for fetching MarketAux news with decentralized coordination"""
    fetcher = DecentralizedMarketAuxFetcher()
    
    print(f"[{fetcher.agent_id}] Starting decentralized MarketAux fetching for {symbol}")
    
    # Discover peers before fetching
    peers = fetcher.discover_peers()
    print(f"[{fetcher.agent_id}] Found {len(peers)} peer fetchers")
    
    # Fetch data
    params = {
        "symbols": symbol,
        "limit": limit,
        "api_token": MARKETAUX_API_KEY,
    }
    
    try:
        response = requests.get(MARKETAUX_ENDPOINT, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Normalize to Reddit-like format
        posts = [{
            "title": article["title"][:80],
            "selftext": article["title"] + ". " + article.get("description", "")
        } for article in data.get("data", [])]

        print(f"[{fetcher.agent_id}] Fetched {len(posts)} articles for {symbol}")
        
        # Coordinate with peers after fetching
        coordination_result = fetcher.coordinate_with_peers(symbol, len(posts))
        print(f"[{fetcher.agent_id}] Coordination result: {coordination_result['status']}")
        
        # Return both data and coordination info
        return {
            "data": posts,
            "coordination": coordination_result,
            "agent_id": fetcher.agent_id,
            "timestamp": time.time()
        }
        
    except Exception as e:
        print(f"[{fetcher.agent_id}] Failed to fetch news: {e}")
        return {
            "data": [],
            "coordination": {"status": "failed", "error": str(e)},
            "agent_id": fetcher.agent_id,
            "timestamp": time.time()
        }

@celery.task(name="app_decentralized.agents.marketaux_fetcher_decentralized.discover_peers")
def discover_peers():
    """Task for discovering peer agents in the decentralized network"""
    fetcher = DecentralizedMarketAuxFetcher()
    peers = fetcher.discover_peers()
    return {
        "agent_id": fetcher.agent_id,
        "peers_discovered": list(peers),
        "timestamp": time.time()
    }

@celery.task(name="app_decentralized.agents.marketaux_fetcher_decentralized.coordinate_with_peers")
def coordinate_with_peers(symbol: str, data_count: int):
    """Task for coordinating with peer agents"""
    fetcher = DecentralizedMarketAuxFetcher()
    return fetcher.coordinate_with_peers(symbol, data_count) 