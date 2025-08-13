import time
import psutil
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

def run_decentralized_mixed(symbol: str, output_csv_path: str = None):
    """
    Run the DECENTRALIZED MIXED-MODE pipeline:
    - Fetchers run in parallel (decentralized coordination)
    - Analyzers run in parallel (decentralized coordination) 
    - Aggregator waits for all to complete (centralized final step)
    - Mixed: Parallel execution + Sequential aggregation
    """
    # Initialize metrics recorder
    if output_csv_path:
        rec = MetricsRecorder(label=f"decentralized_mixed:{symbol}")
        rec.start()
    
    pipeline_start = time.time()
    print(f"[1] 🔄 Starting DECENTRALIZED MIXED-MODE pipeline for {symbol}...")
    print("    - Mode: DECENTRALIZED MIXED (parallel groups + sequential aggregation)")
    print("    - Architecture: HYBRID DECENTRALIZED")
    print("    - Control: Peer coordination + Central aggregation")
    log_system_stats("Pipeline Start")

    print(f"\n[2] 🔄 PHASE 1: PARALLEL FETCHING (Decentralized)")
    
    if output_csv_path:
        with rec.time_block("Parallel Fetching Phase"):
            # Start all fetchers in parallel
            print("    → Starting parallel fetchers with decentralized coordination...")
            
            reddit_task = fetch_reddit_posts.delay(symbol, 25)
            marketaux_task = fetch_marketaux_news.delay(symbol, 50)
            price_task = fetch_price_data.delay(symbol, 30)
            
            print("    🔄 All fetchers started in parallel")
            print("    🔄 Fetchers coordinating peer-to-peer...")
            
            # Wait for all fetchers to complete
            reddit_result = reddit_task.get()
            marketaux_result = marketaux_task.get()
            price_result = price_task.get()
            
            print("    ✅ All fetchers completed with peer coordination")
            print(f"    - Reddit posts: {len(reddit_result)}")
            print(f"    - MarketAux articles: {len(marketaux_result)}")
            print(f"    - Price data points: {len(price_result)}")
    else:
        # Start all fetchers in parallel
        print("    → Starting parallel fetchers with decentralized coordination...")
        
        reddit_task = fetch_reddit_posts.delay(symbol, 25)
        marketaux_task = fetch_marketaux_news.delay(symbol, 50)
        price_task = fetch_price_data.delay(symbol, 30)
        
        print("    🔄 All fetchers started in parallel")
        print("    🔄 Fetchers coordinating peer-to-peer...")
        
        # Wait for all fetchers to complete
        reddit_result = reddit_task.get()
        marketaux_result = marketaux_task.get()
        price_result = price_task.get()
        
        print("    ✅ All fetchers completed with peer coordination")
        print(f"    - Reddit posts: {len(reddit_result)}")
        print(f"    - MarketAux articles: {len(marketaux_result)}")
        print(f"    - Price data points: {len(price_result)}")

    print(f"\n[3] 🔄 PHASE 2: PARALLEL ANALYSIS (Decentralized)")
    
    if output_csv_path:
        with rec.time_block("Parallel Analysis Phase"):
            # Start all analyzers in parallel
            print("    → Starting parallel analyzers with decentralized coordination...")
            
            reddit_sentiment_task = analyze_reddit_sentiment.delay(reddit_result)
            marketaux_sentiment_task = analyze_marketaux_sentiment.delay(marketaux_result)
            price_forecast_task = forecast_price.delay(price_result)
            
            print("    🔄 All analyzers started in parallel")
            print("    🔄 Analyzers coordinating peer-to-peer...")
            
            # Wait for all analyzers to complete
            reddit_sentiment_result = reddit_sentiment_task.get()
            marketaux_sentiment_result = marketaux_sentiment_task.get()
            price_forecast_result = price_forecast_task.get()
            
            print("    ✅ All analyzers completed with peer coordination")
            print(f"    - Reddit sentiment: {len(reddit_sentiment_result)} posts analyzed")
            print(f"    - MarketAux sentiment: {len(marketaux_sentiment_result)} articles analyzed")
            print(f"    - Price forecast: {price_forecast_result}")
    else:
        # Start all analyzers in parallel
        print("    → Starting parallel analyzers with decentralized coordination...")
        
        reddit_sentiment_task = analyze_reddit_sentiment.delay(reddit_result)
        marketaux_sentiment_task = analyze_marketaux_sentiment.delay(marketaux_result)
        price_forecast_task = forecast_price.delay(price_result)
        
        print("    🔄 All analyzers started in parallel")
        print("    🔄 Analyzers coordinating peer-to-peer...")
        
        # Wait for all analyzers to complete
        reddit_sentiment_result = reddit_sentiment_task.get()
        marketaux_sentiment_result = marketaux_sentiment_task.get()
        price_forecast_result = price_forecast_task.get()
        
        print("    ✅ All analyzers completed with peer coordination")
        print(f"    - Reddit sentiment: {len(reddit_sentiment_result)} posts analyzed")
        print(f"    - MarketAux sentiment: {len(marketaux_sentiment_result)} articles analyzed")
        print(f"    - Price forecast: {price_forecast_result}")

    print(f"\n[4] 🔄 PHASE 3: CENTRALIZED AGGREGATION (Sequential)")
    
    if output_csv_path:
        with rec.time_block("Centralized Aggregation Phase"):
            # Final aggregation step (centralized)
            print("    → Starting centralized aggregation...")
            
            final_result = aggregate_price.delay(
                price_forecast_result,
                reddit_sentiment_result,
                marketaux_sentiment_result
            )
            
            print("    🔄 Aggregating all results...")
            final_analysis = final_result.get()
            
            print("    ✅ Final aggregation completed")
            print(f"    - Final decision: {final_analysis.get('decision', 'N/A')}")
            print(f"    - Adjusted price: {final_analysis.get('adjusted_price', 'N/A')}")
    else:
        # Final aggregation step (centralized)
        print("    → Starting centralized aggregation...")
        
        final_result = aggregate_price.delay(
            price_forecast_result,
            reddit_sentiment_result,
            marketaux_sentiment_result
        )
        
        print("    🔄 Aggregating all results...")
        final_analysis = final_result.get()
        
        print("    ✅ Final aggregation completed")
        print(f"    - Final decision: {final_analysis.get('decision', 'N/A')}")
        print(f"    - Adjusted price: {final_analysis.get('adjusted_price', 'N/A')}")

    pipeline_end = time.time()
    log_system_stats("Pipeline End")

    # Stop metrics recorder and save if path provided
    if output_csv_path:
        rec.stop()
        rec.to_csv(output_csv_path)
        print(f"\n📊 Metrics saved to: {output_csv_path}")

    print(f"\n🎉 DECENTRALIZED MIXED-MODE PIPELINE COMPLETED!")
    
    # Display detailed results
    print(f"\n📊 PIPELINE RESULTS:")
    print(f"    🔄 Phase 1 (Parallel Fetchers):")
    print(f"        - Reddit: {len(reddit_result)} posts")
    print(f"        - MarketAux: {len(marketaux_result)} articles")
    print(f"        - Price: {len(price_result)} data points")
    
    print(f"    🔄 Phase 2 (Parallel Analyzers):")
    print(f"        - Reddit Sentiment: {len(reddit_sentiment_result)} analyzed")
    print(f"        - MarketAux Sentiment: {len(marketaux_sentiment_result)} analyzed")
    print(f"        - Price Forecast: {price_forecast_result}")
    
    print(f"    🔄 Phase 3 (Centralized Aggregation):")
    print(f"        - Final Decision: {final_analysis.get('decision', 'N/A')}")
    print(f"        - Adjusted Price: {final_analysis.get('adjusted_price', 'N/A')}")
    
    print(f"\n⏱️  PERFORMANCE:")
    print(f"    - Total Pipeline Time: {pipeline_end - pipeline_start:.2f} sec")
    if output_csv_path:
        print(f"    - MetricsRecorder Time: {rec.total_wall:.2f} sec")
        print(f"    - CPU Time: {rec.cpu_time:.2f} sec")
        print(f"    - Coordination Overhead: {rec.total_wall - sum(rec.stages.values()):.2f} sec")
        print(f"    - Stage Times (from MetricsRecorder):")
        for stage, time_taken in rec.stages.items():
            print(f"        • {stage}: {time_taken:.2f} sec")
    else:
        print(f"    - Parallel Fetchers: Simultaneous execution")
        print(f"    - Parallel Analyzers: Simultaneous execution")
        print(f"    - Sequential Aggregation: Final coordination step")
    
    if output_csv_path:
        print("\n📈 METRICS SUMMARY:")
        print(rec.summary())
    
    print(f"\n🏗️  DECENTRALIZED MIXED-MODE ARCHITECTURE:")
    print(f"    ✅ Fetchers coordinate peer-to-peer (parallel)")
    print(f"    ✅ Analyzers coordinate peer-to-peer (parallel)")
    print(f"    ✅ Aggregator centralizes final results (sequential)")
    print(f"    ✅ Best of both worlds: Speed + Coordination")
    print(f"    🔄 Mixed execution: Parallel groups + Sequential aggregation")

if __name__ == "__main__":
    # Run with metrics recording
    run_decentralized_mixed("TSLA", "results/decentralized_mixed_TSLA.csv") 