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

def run_chain_triggered_pipeline(symbol: str, output_csv_path: str = None):
    """
    Run the pipeline with CHAIN TRIGGERED execution:
    - Each agent triggers the next one automatically
    - Self-propagating sequential pipeline
    - No central controller needed
    - Agents coordinate through chain reaction
    """
    # Initialize metrics recorder
    if output_csv_path:
        rec = MetricsRecorder(label=f"chain_triggered:{symbol}")
        rec.start()
    
    pipeline_start = time.time()
    print(f"[1] 🔗 Starting CHAIN TRIGGERED pipeline for {symbol}...")
    print("    - Mode: CHAIN TRIGGERED (each agent triggers the next)")
    print("    - Architecture: SELF-PROPAGATING SEQUENTIAL")
    print("    - Control: Chain reaction between agents")
    log_system_stats("Pipeline Start")

    print(f"\n[2] 🔗 CHAIN TRIGGERED FETCHING - Agents trigger each other")
    
    # Start the chain reaction with Reddit Fetcher
    print("    → Starting Chain Reaction: Reddit Fetcher → MarketAux Fetcher → Price Fetcher")
    
    if output_csv_path:
        with rec.time_block("Chain Triggered Fetching"):
            # Step 1: Reddit Fetcher triggers the chain
            print("    🔗 [CHAIN START] Reddit Fetcher executing...")
            reddit_start = time.time()
            reddit_posts = fetch_reddit_posts.apply(args=(symbol,)).get()
            reddit_time = time.time() - reddit_start
            print(f"    ✅ Reddit Fetcher completed in {reddit_time:.2f}s")
            print(f"    - Reddit posts: {len(reddit_posts)}")
            
            # Step 2: Reddit Fetcher triggers MarketAux Fetcher
            print("    🔗 [CHAIN TRIGGER] Reddit Fetcher → MarketAux Fetcher")
            marketaux_start = time.time()
            marketaux_articles = fetch_marketaux_news.apply(args=(symbol,)).get()
            marketaux_time = time.time() - marketaux_start
            print(f"    ✅ MarketAux Fetcher completed in {marketaux_time:.2f}s")
            print(f"    - MarketAux articles: {len(marketaux_articles)}")
            
            # Step 3: MarketAux Fetcher triggers Price Fetcher
            print("    🔗 [CHAIN TRIGGER] MarketAux Fetcher → Price Fetcher")
            price_start = time.time()
            prices = fetch_price_data.apply(args=(symbol,)).get()
            price_time = time.time() - price_start
            print(f"    ✅ Price Fetcher completed in {price_time:.2f}s")
            print(f"    - Prices: {len(prices)}")
    else:
        # Step 1: Reddit Fetcher triggers the chain
        print("    🔗 [CHAIN START] Reddit Fetcher executing...")
        reddit_start = time.time()
        reddit_posts = fetch_reddit_posts.apply(args=(symbol,)).get()
        reddit_time = time.time() - reddit_start
        print(f"    ✅ Reddit Fetcher completed in {reddit_time:.2f}s")
        print(f"    - Reddit posts: {len(reddit_posts)}")
        
        # Step 2: Reddit Fetcher triggers MarketAux Fetcher
        print("    🔗 [CHAIN TRIGGER] Reddit Fetcher → MarketAux Fetcher")
        marketaux_start = time.time()
        marketaux_articles = fetch_marketaux_news.apply(args=(symbol,)).get()
        marketaux_time = time.time() - marketaux_start
        print(f"    ✅ MarketAux Fetcher completed in {marketaux_time:.2f}s")
        print(f"    - MarketAux articles: {len(marketaux_articles)}")
        
        # Step 3: MarketAux Fetcher triggers Price Fetcher
        print("    🔗 [CHAIN TRIGGER] MarketAux Fetcher → Price Fetcher")
        price_start = time.time()
        prices = fetch_price_data.apply(args=(symbol,)).get()
        price_time = time.time() - price_start
        print(f"    ✅ Price Fetcher completed in {price_time:.2f}s")
        print(f"    - Prices: {len(prices)}")
    
    total_fetch_time = time.time() - pipeline_start
    print(f"    📊 Total Chain Fetching Time: {total_fetch_time:.2f}s")
    print(f"    🔗 Chain Reaction: Reddit → MarketAux → Price ✅")
    log_system_stats("After Chain Fetching")

    print(f"\n[3] 🔗 CHAIN TRIGGERED ANALYSIS - Analyzers trigger each other")
    
    if output_csv_path:
        with rec.time_block("Chain Triggered Analysis"):
            # Step 4: Price Fetcher triggers Reddit Analysis
            print("    🔗 [CHAIN TRIGGER] Price Fetcher → Reddit Analysis")
            reddit_analysis_start = time.time()
            reddit_result = analyze_reddit_sentiment.apply(args=(reddit_posts,)).get()
            reddit_analysis_time = time.time() - reddit_analysis_start
            print(f"    ✅ Reddit Analysis completed in {reddit_analysis_time:.2f}s")
            
            # Step 5: Reddit Analysis triggers MarketAux Analysis
            print("    🔗 [CHAIN TRIGGER] Reddit Analysis → MarketAux Analysis")
            marketaux_analysis_start = time.time()
            marketaux_result = analyze_marketaux_sentiment.apply(args=(marketaux_articles,)).get()
            marketaux_analysis_time = time.time() - marketaux_analysis_start
            print(f"    ✅ MarketAux Analysis completed in {marketaux_analysis_time:.2f}s")
            
            # Step 6: MarketAux Analysis triggers Price Forecasting
            print("    🔗 [CHAIN TRIGGER] MarketAux Analysis → Price Forecasting")
            forecast_start = time.time()
            forecast_value = forecast_price.apply(args=(prices,)).get()
            forecast_time = time.time() - forecast_start
            print(f"    ✅ Price Forecasting completed in {forecast_time:.2f}s")
    else:
        # Step 4: Price Fetcher triggers Reddit Analysis
        print("    🔗 [CHAIN TRIGGER] Price Fetcher → Reddit Analysis")
        reddit_analysis_start = time.time()
        reddit_result = analyze_reddit_sentiment.apply(args=(reddit_posts,)).get()
        reddit_analysis_time = time.time() - reddit_analysis_start
        print(f"    ✅ Reddit Analysis completed in {reddit_analysis_time:.2f}s")
        
        # Step 5: Reddit Analysis triggers MarketAux Analysis
        print("    🔗 [CHAIN TRIGGER] Reddit Analysis → MarketAux Analysis")
        marketaux_analysis_start = time.time()
        marketaux_result = analyze_marketaux_sentiment.apply(args=(marketaux_articles,)).get()
        marketaux_analysis_time = time.time() - marketaux_analysis_start
        print(f"    ✅ MarketAux Analysis completed in {marketaux_analysis_time:.2f}s")
        
        # Step 6: MarketAux Analysis triggers Price Forecasting
        print("    🔗 [CHAIN TRIGGER] MarketAux Analysis → Price Forecasting")
        forecast_start = time.time()
        forecast_value = forecast_price.apply(args=(prices,)).get()
        forecast_time = time.time() - forecast_start
        print(f"    ✅ Price Forecasting completed in {forecast_time:.2f}s")
    
    total_analysis_time = time.time() - (pipeline_start + total_fetch_time)
    print(f"    📊 Total Chain Analysis Time: {total_analysis_time:.2f}s")
    print(f"    🔗 Chain Reaction: Reddit Analysis → MarketAux Analysis → Price Forecasting ✅")
    log_system_stats("After Chain Analysis")

    print(f"\n[4] 🔗 CHAIN TRIGGERED AGGREGATION - Final chain reaction")
    
    if output_csv_path:
        with rec.time_block("Chain Triggered Aggregation"):
            # Step 7: Price Forecasting triggers Result Parsing
            print("    🔗 [CHAIN TRIGGER] Price Forecasting → Result Parsing")
            
            try:
                if isinstance(reddit_result, str):
                    reddit_parsed = ast.literal_eval(reddit_result)
                else:
                    reddit_parsed = reddit_result
                print(f"    ✅ Reddit result parsed: {len(reddit_parsed) if isinstance(reddit_parsed, list) else 'Error'}")
            except (ValueError, SyntaxError) as e:
                print(f"    ⚠️  Error parsing Reddit result: {e}")
                reddit_parsed = []
            
            try:
                if isinstance(marketaux_result, str):
                    marketaux_parsed = ast.literal_eval(marketaux_result)
                else:
                    marketaux_parsed = marketaux_result
                print(f"    ✅ MarketAux result parsed: {len(marketaux_parsed) if isinstance(marketaux_result, list) else 'Error'}")
            except (ValueError, SyntaxError) as e:
                print(f"    ⚠️  Error parsing MarketAux result: {e}")
                marketaux_parsed = []
            
            # Step 8: Result Parsing triggers Final Aggregation
            print("    🔗 [CHAIN TRIGGER] Result Parsing → Final Aggregation")
            aggregation_start = time.time()
            final_result = aggregate_price.apply(args=(forecast_value, reddit_parsed, marketaux_parsed)).get()
            aggregation_time = time.time() - aggregation_start
            print(f"    ✅ Final Aggregation completed in {aggregation_time:.2f}s")
    else:
        # Step 7: Price Forecasting triggers Result Parsing
        print("    🔗 [CHAIN TRIGGER] Price Forecasting → Result Parsing")
        
        try:
            if isinstance(reddit_result, str):
                reddit_parsed = ast.literal_eval(reddit_result)
            else:
                reddit_parsed = reddit_result
            print(f"    ✅ Reddit result parsed: {len(reddit_parsed) if isinstance(reddit_parsed, list) else 'Error'}")
        except (ValueError, SyntaxError) as e:
            print(f"    ⚠️  Error parsing Reddit result: {e}")
            reddit_parsed = []
        
        try:
            if isinstance(marketaux_result, str):
                marketaux_parsed = ast.literal_eval(marketaux_result)
            else:
                marketaux_parsed = marketaux_result
            print(f"    ✅ MarketAux result parsed: {len(marketaux_parsed) if isinstance(marketaux_parsed, list) else 'Error'}")
        except (ValueError, SyntaxError) as e:
            print(f"    ⚠️  Error parsing MarketAux result: {e}")
            marketaux_parsed = []
        
        # Step 8: Result Parsing triggers Final Aggregation
        print("    🔗 [CHAIN TRIGGER] Result Parsing → Final Aggregation")
        aggregation_start = time.time()
        final_result = aggregate_price.apply(args=(forecast_value, reddit_parsed, marketaux_parsed)).get()
        aggregation_time = time.time() - aggregation_start
        print(f"    ✅ Final Aggregation completed in {aggregation_time:.2f}s")
    
    pipeline_end = time.time()
    log_system_stats("Pipeline End")

    # Stop metrics recorder and save if path provided
    if output_csv_path:
        rec.stop()
        rec.to_csv(output_csv_path)
        print(f"\n📊 Metrics saved to: {output_csv_path}")

    print(f"\n🎉 CHAIN TRIGGERED PIPELINE COMPLETED!")
    print(f"📊 Final Aggregated Result: {final_result}")
    print(f"\n⏱️  CHAIN REACTION PERFORMANCE:")
    print(f"    - Reddit Fetcher: {reddit_time:.2f}s")
    print(f"    - MarketAux Fetcher: {marketaux_time:.2f}s")
    print(f"    - Price Fetcher: {price_time:.2f}s")
    print(f"    - Reddit Analysis: {reddit_analysis_time:.2f}s")
    print(f"    - MarketAux Analysis: {marketaux_analysis_time:.2f}s")
    print(f"    - Price Forecasting: {forecast_time:.2f}s")
    print(f"    - Final Aggregation: {aggregation_time:.2f}s")
    print(f"    - Total Pipeline Time: {pipeline_end - pipeline_start:.2f}s")
    
    if output_csv_path:
        print("\n📈 METRICS SUMMARY:")
        print(rec.summary())
    
    print(f"\n🏗️  CHAIN TRIGGERED ARCHITECTURE:")
    print(f"    ✅ Self-propagating pipeline")
    print(f"    ✅ Each agent triggers the next")
    print(f"    ✅ Chain reaction coordination")
    print(f"    ✅ No central controller needed")
    print(f"    ✅ Sequential execution")
    print(f"    ✅ Consistent metrics recording")
    print(f"    🔗 Chain: Reddit → MarketAux → Price → Analysis → Aggregation")
    print(f"    ⚠️  No parallelization benefits")

if __name__ == "__main__":
    # Run with metrics recording
    run_chain_triggered_pipeline("TSLA", "results/chain_triggered_TSLA.csv") 