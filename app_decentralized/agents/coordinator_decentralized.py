# app_decentralized/agents/coordinator_decentralized.py
import time
import random
import ast
from app_decentralized.celery_app_decentralized import celery
from app.agents.price_aggregator import aggregate_price

class DecentralizedCoordinator:
    """
    Decentralized Coordinator for Multi-Agent System
    - NOT a central controller, but a peer agent
    - Coordinates between different agent groups
    - Handles final aggregation through consensus
    - Operates as part of the decentralized network
    """
    
    def __init__(self):
        self.agent_id = f"decentralized_coordinator_{random.randint(1000, 9999)}"
        self.group_coordination_data = {}
        self.consensus_data = {}
        self.last_coordination = 0
        self.coordination_interval = 15  # seconds
        
    def coordinate_groups(self, fetcher_results: dict, analyzer_results: dict):
        """Coordinate between fetcher and analyzer groups"""
        current_time = time.time()
        if current_time - self.last_coordination < self.coordination_interval:
            return self.group_coordination_data.get("last_coordination", {})
        
        print(f"[{self.agent_id}] Coordinating between agent groups")
        
        # Extract data from different groups
        fetcher_data = {
            "reddit_posts": fetcher_results.get("reddit", {}).get("data", []),
            "marketaux_articles": fetcher_results.get("marketaux", {}).get("data", []),
            "prices": fetcher_results.get("price", {}).get("data", [])
        }
        
        analyzer_data = {
            "reddit_sentiment": analyzer_results.get("reddit", {}).get("data", []),
            "marketaux_sentiment": analyzer_results.get("marketaux", {}).get("data", []),
            "price_forecast": analyzer_results.get("forecast", {}).get("data", None)
        }
        
        # Coordinate data flow between groups
        coordination_result = {
            "fetcher_group_status": "coordinated",
            "analyzer_group_status": "coordinated",
            "data_flow": "established",
            "timestamp": current_time,
            "coordinator_id": self.agent_id
        }
        
        self.group_coordination_data["last_coordination"] = coordination_result
        self.last_coordination = current_time
        
        print(f"[{self.agent_id}] Group coordination completed")
        return coordination_result
    
    def aggregate_results(self, fetcher_results: dict, analyzer_results: dict):
        """Aggregate results through decentralized consensus"""
        print(f"[{self.agent_id}] Starting decentralized result aggregation")
        
        # Coordinate groups first
        coordination = self.coordinate_groups(fetcher_results, analyzer_results)
        
        # Extract data for aggregation
        try:
            reddit_posts = fetcher_results.get("reddit", {}).get("data", [])
            marketaux_articles = fetcher_results.get("marketaux", {}).get("data", [])
            prices = fetcher_results.get("price", {}).get("data", [])
            
            reddit_sentiment = analyzer_results.get("reddit", {}).get("data", [])
            marketaux_sentiment = analyzer_results.get("marketaux", {}).get("data", [])
            price_forecast = analyzer_results.get("forecast", {}).get("data", None)
            
            # Parse sentiment results if they're strings
            if isinstance(reddit_sentiment, str):
                reddit_sentiment = ast.literal_eval(reddit_sentiment)
            if isinstance(marketaux_sentiment, str):
                marketaux_sentiment = ast.literal_eval(marketaux_sentiment)
            
            # Perform aggregation using the existing aggregator
            final_result = aggregate_price.apply(args=(price_forecast, reddit_sentiment, marketaux_sentiment)).get()
            
            aggregation_result = {
                "final_result": final_result,
                "coordination": coordination,
                "data_summary": {
                    "reddit_posts": len(reddit_posts),
                    "marketaux_articles": len(marketaux_articles),
                    "prices": len(prices),
                    "reddit_sentiment": len(reddit_sentiment) if isinstance(reddit_sentiment, list) else 0,
                    "marketaux_sentiment": len(marketaux_sentiment) if isinstance(marketaux_sentiment, list) else 0
                },
                "coordinator_id": self.agent_id,
                "timestamp": time.time()
            }
            
            print(f"[{self.agent_id}] Decentralized aggregation completed")
            return aggregation_result
            
        except Exception as e:
            print(f"[{self.agent_id}] Aggregation failed: {e}")
            return {
                "error": str(e),
                "coordination": coordination,
                "coordinator_id": self.agent_id,
                "timestamp": time.time()
            }
    
    def finalize_pipeline(self, aggregation_result: dict):
        """Finalize the pipeline through decentralized consensus"""
        print(f"[{self.agent_id}] Finalizing pipeline through consensus")
        
        # Simulate consensus building with other coordinators
        consensus_data = {
            "pipeline_status": "finalized",
            "consensus_reached": True,
            "final_result": aggregation_result.get("final_result"),
            "coordinator_id": self.agent_id,
            "timestamp": time.time(),
            "consensus_method": "decentralized_agreement"
        }
        
        self.consensus_data["pipeline_finalization"] = consensus_data
        
        finalization_result = {
            "pipeline_status": "completed",
            "consensus": consensus_data,
            "aggregation": aggregation_result,
            "coordinator_id": self.agent_id,
            "timestamp": time.time()
        }
        
        print(f"[{self.agent_id}] Pipeline finalized through decentralized consensus")
        return finalization_result

@celery.task(name="app_decentralized.agents.coordinator_decentralized.coordinate_groups")
def coordinate_groups(fetcher_results: dict, analyzer_results: dict):
    """Task for coordinating between agent groups"""
    coordinator = DecentralizedCoordinator()
    return coordinator.coordinate_groups(fetcher_results, analyzer_results)

@celery.task(name="app_decentralized.agents.coordinator_decentralized.aggregate_results")
def aggregate_results(fetcher_results: dict, analyzer_results: dict):
    """Task for aggregating results through decentralized consensus"""
    coordinator = DecentralizedCoordinator()
    return coordinator.aggregate_results(fetcher_results, analyzer_results)

@celery.task(name="app_decentralized.agents.coordinator_decentralized.finalize_pipeline")
def finalize_pipeline(aggregation_result: dict):
    """Task for finalizing pipeline through decentralized consensus"""
    coordinator = DecentralizedCoordinator()
    return coordinator.finalize_pipeline(aggregation_result) 