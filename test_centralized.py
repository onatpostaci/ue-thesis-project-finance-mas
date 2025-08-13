import time
import psutil
import ast
from app.utils.metrics import MetricsRecorder
from app.agents.reddit_fetcher import fetch_reddit_posts
from app.agents.marketaux_fetcher import fetch_marketaux_news
from app.agents.price_fetcher import fetch_price_data
from app.agents.semantic_analyzer import analyze_reddit_sentiment, analyze_marketaux_sentiment
from app.agents.price_forecaster import forecast_price
from app.agents.price_aggregator import aggregate_price

def log_system_stats(tag: str):
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    print(f"    [{tag}] CPU Usage: {cpu:.2f}% | Memory Usage: {memory:.2f}%")

class CentralController:
    """
    Central Controller for Multi-Agent System
    - Controls all agent execution
    - Manages workflow and dependencies
    - Handles error recovery and retries
    - Provides centralized monitoring and logging
    """
    
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.agents_status = {}
        self.execution_log = []
        self.start_time = None
        self.end_time = None
        
    def log_agent_action(self, agent_name: str, action: str, status: str, duration: float = None):
        """Log agent actions for centralized monitoring"""
        log_entry = {
            "timestamp": time.time(),
            "agent": agent_name,
            "action": action,
            "status": status,
            "duration": duration
        }
        self.execution_log.append(log_entry)
        print(f"    [CONTROLLER] {agent_name}: {action} - {status} ({duration:.2f}s)" if duration else f"    [CONTROLLER] {agent_name}: {action} - {status}")
    
    def check_agent_health(self, agent_name: str):
        """Check if agent is healthy and ready"""
        # In a real system, this would check agent health, availability, etc.
        return True
    
    def execute_with_retry(self, agent_task, agent_name: str, max_retries: int = 3):
        """Execute agent task with retry logic and centralized control"""
        for attempt in range(max_retries):
            try:
                if not self.check_agent_health(agent_name):
                    raise Exception(f"Agent {agent_name} is not healthy")
                
                start_time = time.time()
                result = agent_task.get()
                duration = time.time() - start_time
                
                self.log_agent_action(agent_name, "EXECUTION", "SUCCESS", duration)
                self.agents_status[agent_name] = "SUCCESS"
                return result
                
            except Exception as e:
                self.log_agent_action(agent_name, f"EXECUTION_ATTEMPT_{attempt+1}", f"FAILED: {str(e)}")
                if attempt == max_retries - 1:
                    self.agents_status[agent_name] = "FAILED"
                    raise e
                time.sleep(1)  # Wait before retry
    
    def run_pipeline_centralized(self, output_csv_path: str = None):
        """
        Run the pipeline with CENTRALIZED coordination:
        - Central controller orchestrates all agents
        - Full control over execution order and timing
        - Centralized error handling and recovery
        - Centralized monitoring and logging
        """
        # Initialize metrics recorder
        if output_csv_path:
            rec = MetricsRecorder(label=f"centralized:{self.symbol}")
            rec.start()
        
        self.start_time = time.time()
        print(f"[1] 🎯 Starting CENTRALIZED pipeline for {self.symbol}...")
        print("    - Mode: CENTRALIZED COORDINATION (controller-driven)")
        print("    - Architecture: FULLY CENTRALIZED (central orchestrator)")
        print("    - Control: Complete central control over all agents")
        log_system_stats("Pipeline Start")

        print(f"\n[2] 📥 CENTRALIZED FETCHING - Controller orchestrates all fetchers")
        
        # Controller decides execution order and monitors each fetcher
        with rec.time_block("Fetchers (Centralized Control)") if output_csv_path else nullcontext():
            # Step 1: Reddit Fetcher (Controller decides when to start)
            print("    → [CONTROLLER] Starting Reddit Fetcher...")
            reddit_task = fetch_reddit_posts.delay(self.symbol, 25)
            reddit_posts = self.execute_with_retry(reddit_task, "Reddit Fetcher")
            print(f"    ✅ Reddit Fetcher completed: {len(reddit_posts)} posts")
            
            # Step 2: MarketAux Fetcher (Controller decides when to start)
            print("    → [CONTROLLER] Starting MarketAux Fetcher...")
            marketaux_task = fetch_marketaux_news.delay(self.symbol, 50)
            marketaux_articles = self.execute_with_retry(marketaux_task, "MarketAux Fetcher")
            print(f"    ✅ MarketAux Fetcher completed: {len(marketaux_articles)} articles")
            
            # Step 3: Price Fetcher (Controller decides when to start)
            print("    → [CONTROLLER] Starting Price Fetcher...")
            price_task = fetch_price_data.delay(self.symbol, 30)
            prices = self.execute_with_retry(price_task, "Price Fetcher")
            print(f"    ✅ Price Fetcher completed: {len(prices)} prices")
        
        log_system_stats("After Fetching")

        print(f"\n[3] 🔍 CENTRALIZED ANALYSIS - Controller orchestrates all analyzers")
        
        with rec.time_block("Analyzers (Centralized Control)") if output_csv_path else nullcontext():
            # Step 4: Reddit Sentiment Analysis (Controller decides when to start)
            print("    → [CONTROLLER] Starting Reddit Sentiment Analysis...")
            reddit_analysis_task = analyze_reddit_sentiment.delay(reddit_posts)
            reddit_result = self.execute_with_retry(reddit_analysis_task, "Reddit Analyzer")
            print(f"    ✅ Reddit Analysis completed")
            
            # Step 5: MarketAux Sentiment Analysis (Controller decides when to start)
            print("    → [CONTROLLER] Starting MarketAux Sentiment Analysis...")
            marketaux_analysis_task = analyze_marketaux_sentiment.delay(marketaux_articles)
            marketaux_result = self.execute_with_retry(marketaux_analysis_task, "MarketAux Analyzer")
            print(f"    ✅ MarketAux Analysis completed")
            
            # Step 6: Price Forecasting (Controller decides when to start)
            print("    → [CONTROLLER] Starting Price Forecasting...")
            forecast_task = forecast_price.delay(prices)
            forecast_value = self.execute_with_retry(forecast_task, "Price Forecaster")
            print(f"    ✅ Price Forecasting completed")
        
        log_system_stats("After Analysis")

        print(f"\n[4] 🎯 CENTRALIZED AGGREGATION - Controller orchestrates final step")
        
        with rec.time_block("Aggregation (Centralized Control)") if output_csv_path else nullcontext():
            # Controller handles result parsing and validation
            print("    → [CONTROLLER] Parsing and validating results...")
            
            try:
                if isinstance(reddit_result, str):
                    reddit_parsed = ast.literal_eval(reddit_result)
                else:
                    reddit_parsed = reddit_result
                print(f"    ✅ Reddit result validated: {len(reddit_parsed) if isinstance(reddit_parsed, list) else 'Error'}")
            except (ValueError, SyntaxError) as e:
                print(f"    ⚠️  [CONTROLLER] Reddit result validation failed: {e}")
                reddit_parsed = []
            
            try:
                if isinstance(marketaux_result, str):
                    marketaux_parsed = ast.literal_eval(marketaux_result)
                else:
                    marketaux_parsed = marketaux_result
                print(f"    ✅ MarketAux result validated: {len(marketaux_parsed) if isinstance(marketaux_parsed, list) else 'Error'}")
            except (ValueError, SyntaxError) as e:
                print(f"    ⚠️  [CONTROLLER] MarketAux result validation failed: {e}")
                marketaux_parsed = []
            
            # Step 7: Final Aggregation (Controller decides when to start)
            print("    → [CONTROLLER] Starting Final Aggregation...")
            aggregation_task = aggregate_price.delay(forecast_value, reddit_parsed, marketaux_parsed)
            final_result = self.execute_with_retry(aggregation_task, "Price Aggregator")
            print(f"    ✅ Final Aggregation completed")
        
        self.end_time = time.time()
        log_system_stats("Pipeline End")

        # Stop metrics recorder and save if path provided
        if output_csv_path:
            rec.stop()
            rec.to_csv(output_csv_path)
            print(f"\n📊 Metrics saved to: {output_csv_path}")

        print(f"\n🎉 CENTRALIZED PIPELINE COMPLETED!")
        print(f"📊 Final Aggregated Result: {final_result}")
        print(f"\n⏱️  CENTRALIZED EXECUTION SUMMARY:")
        print(f"    - Total Pipeline Time: {self.end_time - self.start_time:.2f}s")
        print(f"    - Agents Executed: {len(self.agents_status)}")
        print(f"    - Successful Agents: {sum(1 for status in self.agents_status.values() if status == 'SUCCESS')}")
        print(f"    - Failed Agents: {sum(1 for status in self.agents_status.values() if status == 'FAILED')}")
        
        if output_csv_path:
            print("\n📈 METRICS SUMMARY:")
            print(rec.summary())
        
        print(f"\n🏗️  CENTRALIZED ARCHITECTURE:")
        print(f"    ✅ Complete central control over all agents")
        print(f"    ✅ Centralized error handling and recovery")
        print(f"    ✅ Centralized monitoring and logging")
        print(f"    ✅ Predictable execution order")
        print(f"    ✅ Centralized decision making")
        print(f"    ✅ Consistent metrics recording")
        print(f"    ⚠️  Single point of failure (controller)")
        print(f"    ⚠️  No autonomous agent coordination")
        
        # Display execution log
        print(f"\n📋 CENTRALIZED EXECUTION LOG:")
        for entry in self.execution_log:
            timestamp = time.strftime("%H:%M:%S", time.localtime(entry["timestamp"]))
            print(f"    [{timestamp}] {entry['agent']}: {entry['action']} - {entry['status']}")

# Context manager for conditional time blocks
class nullcontext:
    def __enter__(self): return None
    def __exit__(self, *args): return None

if __name__ == "__main__":
    # Create central controller and run pipeline
    controller = CentralController("TSLA")
    controller.run_pipeline_centralized("results/centralized_TSLA.csv")