# app_decentralized/agents/semantic_analyzer_decentralized.py
import time
import random
from app_decentralized.celery_app_decentralized import celery
from app.utils.llm_client import analyze_sentiment

class DecentralizedSemanticAnalyzer:
    """Decentralized Semantic Analyzer with peer collaboration and insight sharing"""
    
    def __init__(self):
        self.agent_id = f"semantic_analyzer_{random.randint(1000, 9999)}"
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
            "price_forecaster_1234",
            "semantic_analyzer_5678", 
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
            "strategy": "collaborative_analysis"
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
            "type": "insight_sharing"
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

@celery.task(name="app_decentralized.agents.semantic_analyzer_decentralized.analyze_reddit_sentiment")
def analyze_reddit_sentiment(posts: list):
    """Main task for analyzing Reddit sentiment with decentralized collaboration"""
    analyzer = DecentralizedSemanticAnalyzer()
    
    print(f"[{analyzer.agent_id}] Starting decentralized Reddit sentiment analysis")
    
    # Discover peers before analysis
    peers = analyzer.discover_peers()
    print(f"[{analyzer.agent_id}] Found {len(peers)} peer analyzers")
    
    try:
        # Perform sentiment analysis
        result = analyze_sentiment(posts)
        print(f"[{analyzer.agent_id}] Reddit sentiment analysis completed")
        
        # Collaborate with peers after analysis
        collaboration_result = analyzer.collaborate_with_peers("reddit_sentiment", len(posts), len(result) if isinstance(result, list) else 0)
        print(f"[{analyzer.agent_id}] Collaboration result: {collaboration_result['status']}")
        
        # Share insights with peers
        insights = {
            "sentiment_distribution": "analyzed",
            "data_quality": "good" if len(posts) > 10 else "limited",
            "analysis_confidence": "high" if len(result) > 0 else "low"
        }
        insight_result = analyzer.share_insights("reddit_sentiment", insights)
        print(f"[{analyzer.agent_id}] Insight sharing result: {insight_result['status']}")
        
        # Return both analysis results and collaboration info
        return {
            "data": result,
            "collaboration": collaboration_result,
            "insights": insight_result,
            "agent_id": analyzer.agent_id,
            "timestamp": time.time()
        }
        
    except Exception as e:
        print(f"[{analyzer.agent_id}] Sentiment analysis failed: {e}")
        return {
            "data": {"error": str(e)},
            "collaboration": {"status": "failed", "error": str(e)},
            "insights": {"status": "failed", "error": str(e)},
            "agent_id": analyzer.agent_id,
            "timestamp": time.time()
        }

@celery.task(name="app_decentralized.agents.semantic_analyzer_decentralized.analyze_marketaux_sentiment")
def analyze_marketaux_sentiment(posts: list):
    """Main task for analyzing MarketAux sentiment with decentralized collaboration"""
    analyzer = DecentralizedSemanticAnalyzer()
    
    print(f"[{analyzer.agent_id}] Starting decentralized MarketAux sentiment analysis")
    
    # Discover peers before analysis
    peers = analyzer.discover_peers()
    print(f"[{analyzer.agent_id}] Found {len(peers)} peer analyzers")
    
    try:
        # Perform sentiment analysis
        result = analyze_sentiment(posts)
        print(f"[{analyzer.agent_id}] MarketAux sentiment analysis completed")
        
        # Collaborate with peers after analysis
        collaboration_result = analyzer.collaborate_with_peers("marketaux_sentiment", len(posts), len(result) if isinstance(result, list) else 0)
        print(f"[{analyzer.agent_id}] Collaboration result: {collaboration_result['status']}")
        
        # Share insights with peers
        insights = {
            "sentiment_distribution": "analyzed",
            "data_quality": "good" if len(posts) > 5 else "limited",
            "analysis_confidence": "high" if len(result) > 0 else "low"
        }
        insight_result = analyzer.share_insights("marketaux_sentiment", insights)
        print(f"[{analyzer.agent_id}] Insight sharing result: {insight_result['status']}")
        
        # Return both analysis results and collaboration info
        return {
            "data": result,
            "collaboration": collaboration_result,
            "insights": insight_result,
            "agent_id": analyzer.agent_id,
            "timestamp": time.time()
        }
        
    except Exception as e:
        print(f"[{analyzer.agent_id}] Sentiment analysis failed: {e}")
        return {
            "data": {"error": str(e)},
            "collaboration": {"status": "failed", "error": str(e)},
            "insights": {"status": "failed", "error": str(e)},
            "agent_id": analyzer.agent_id,
            "timestamp": time.time()
        }

@celery.task(name="app_decentralized.agents.semantic_analyzer_decentralized.collaborate_with_peers")
def collaborate_with_peers(analysis_type: str, data_count: int, result_count: int):
    """Task for collaborating with peer analyzers"""
    analyzer = DecentralizedSemanticAnalyzer()
    return analyzer.collaborate_with_peers(analysis_type, data_count, result_count)

@celery.task(name="app_decentralized.agents.semantic_analyzer_decentralized.share_insights")
def share_insights(analysis_type: str, insights: dict):
    """Task for sharing insights with peer analyzers"""
    analyzer = DecentralizedSemanticAnalyzer()
    return analyzer.share_insights(analysis_type, insights) 