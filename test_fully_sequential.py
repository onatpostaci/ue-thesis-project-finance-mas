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

def run_fully_sequential_pipeline(symbol: str, output_csv_path: str = None):
    """
    Run the pipeline in FULLY SEQUENTIAL mode:
    - One agent at a time, no parallelization
    - Sequential coordination between all agents
    - Complete dependency chain
    - Uses MetricsRecorder for consistent metrics
    """
    # Initialize metrics recorder
    if output_csv_path:
        rec = MetricsRecorder(label=f"fully_sequential:{symbol}")
        rec.start()
    
    pipeline_start = time.time()
    print(f"[1] 🚀 Starting FULLY SEQUENTIAL pipeline for {symbol}...")
    print("    - Mode: FULLY SEQUENTIAL (one agent at a time)")
    print("    - Architecture: SEQUENTIAL COORDINATION (no parallelization)")
    print("    - Control: Sequential execution with sequential coordination")
    log_system_stats("Pipeline Start")

    print(f"\n[2] 📥 SEQUENTIAL FETCHING - One fetcher at a time with coordination")
    
    # Step 1: Reddit Fetcher
    if output_csv_path:
        with rec.time_block("Reddit Fetcher"):
            print("    → Starting Reddit Fetcher...")
            reddit_start = time.time()
            reddit_posts = fetch_reddit_posts.apply(args=(symbol,)).get()
            reddit_time = time.time() - reddit_start
            print(f"    ✅ Reddit Fetcher completed in {reddit_time:.2f}s")
            print(f"    - Reddit posts: {len(reddit_posts)}")
    else:
        print("    → Starting Reddit Fetcher...")
        reddit_start = time.time()
        reddit_posts = fetch_reddit_posts.apply(args=(symbol,)).get()
        reddit_time = time.time() - reddit_start
        print(f"    ✅ Reddit Fetcher completed in {reddit_time:.2f}s")
        print(f"    - Reddit posts: {len(reddit_posts)}")
    
    # Step 2: MarketAux Fetcher
    if output_csv_path:
        with rec.time_block("MarketAux Fetcher"):
            print("    → Starting MarketAux Fetcher...")
            marketaux_start = time.time()
            marketaux_articles = fetch_marketaux_news.apply(args=(symbol,)).get()
            marketaux_time = time.time() - marketaux_start
            print(f"    ✅ MarketAux Fetcher completed in {marketaux_time:.2f}s")
            print(f"    - MarketAux articles: {len(marketaux_articles)}")
    else:
        print("    → Starting MarketAux Fetcher...")
        marketaux_start = time.time()
        marketaux_articles = fetch_marketaux_news.apply(args=(symbol,)).get()
        marketaux_time = time.time() - marketaux_start
        print(f"    ✅ MarketAux Fetcher completed in {marketaux_time:.2f}s")
        print(f"    - MarketAux articles: {len(marketaux_articles)}")
    
    # Step 3: Price Fetcher
    if output_csv_path:
        with rec.time_block("Price Fetcher"):
            print("    → Starting Price Fetcher...")
            price_start = time.time()
            prices = fetch_price_data.apply(args=(symbol,)).get()
            price_time = time.time() - price_start
            print(f"    ✅ Price Fetcher completed in {price_time:.2f}s")
            print(f"    - Prices: {len(prices)}")
    else:
        print("    → Starting Price Fetcher...")
        price_start = time.time()
        prices = fetch_price_data.apply(args=(symbol,)).get()
        price_time = time.time() - price_start
        print(f"    ✅ Price Fetcher completed in {price_time:.2f}s")
        print(f"    - Prices: {len(prices)}")
    
    total_fetch_time = time.time() - pipeline_start
    print(f"    📊 Total Fetching Time: {total_fetch_time:.2f}s")
    log_system_stats("After Fetching")

    print(f"\n[3] 🔍 SEQUENTIAL ANALYSIS - One analyzer at a time with coordination")
    
    # Step 4: Reddit Sentiment Analysis
    if output_csv_path:
        with rec.time_block("Reddit Sentiment Analysis"):
            print("    → Starting Reddit Sentiment Analysis...")
            reddit_analysis_start = time.time()
            reddit_result = analyze_reddit_sentiment.apply(args=(reddit_posts,)).get()
            reddit_analysis_time = time.time() - reddit_analysis_start
            print(f"    ✅ Reddit Analysis completed in {reddit_analysis_time:.2f}s")
    else:
        print("    → Starting Reddit Sentiment Analysis...")
        reddit_analysis_start = time.time()
        reddit_result = analyze_reddit_sentiment.apply(args=(reddit_posts,)).get()
        reddit_analysis_time = time.time() - reddit_analysis_start
        print(f"    ✅ Reddit Analysis completed in {reddit_analysis_time:.2f}s")
    
    # Step 5: MarketAux Sentiment Analysis
    if output_csv_path:
        with rec.time_block("MarketAux Sentiment Analysis"):
            print("    → Starting MarketAux Sentiment Analysis...")
            marketaux_analysis_start = time.time()
            marketaux_result = analyze_marketaux_sentiment.apply(args=(marketaux_articles,)).get()
            marketaux_analysis_time = time.time() - marketaux_analysis_start
            print(f"    ✅ MarketAux Analysis completed in {marketaux_analysis_time:.2f}s")
    else:
        print("    → Starting MarketAux Sentiment Analysis...")
        marketaux_analysis_start = time.time()
        marketaux_result = analyze_marketaux_sentiment.apply(args=(marketaux_articles,)).get()
        marketaux_analysis_time = time.time() - marketaux_analysis_start
        print(f"    ✅ MarketAux Analysis completed in {marketaux_analysis_time:.2f}s")
    
    # Step 6: Price Forecasting
    if output_csv_path:
        with rec.time_block("Price Forecasting"):
            print("    → Starting Price Forecasting...")
            forecast_start = time.time()
            forecast_value = forecast_price.apply(args=(prices,)).get()
            forecast_time = time.time() - forecast_start
            print(f"    ✅ Price Forecasting completed in {forecast_time:.2f}s")
    else:
        print("    → Starting Price Forecasting...")
        forecast_start = time.time()
        forecast_value = forecast_price.apply(args=(prices,)).get()
        forecast_time = time.time() - forecast_start
        print(f"    ✅ Price Forecasting completed in {forecast_time:.2f}s")
    
    total_analysis_time = time.time() - (pipeline_start + total_fetch_time)
    print(f"    📊 Total Analysis Time: {total_analysis_time:.2f}s")
    log_system_stats("After Analysis")

    print(f"\n[4] 🎯 SEQUENTIAL AGGREGATION - Final step with coordination")
    
    # Parse results safely
    if output_csv_path:
        with rec.time_block("Result Parsing and Aggregation"):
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
            
            # Step 7: Final Aggregation
            print("    → Starting Final Aggregation...")
            aggregation_start = time.time()
            final_result = aggregate_price.apply(args=(forecast_value, reddit_parsed, marketaux_parsed)).get()
            aggregation_time = time.time() - aggregation_start
            print(f"    ✅ Final Aggregation completed in {aggregation_time:.2f}s")
    else:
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
        
        # Step 7: Final Aggregation
        print("    → Starting Final Aggregation...")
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

    print(f"\n🎉 FULLY SEQUENTIAL PIPELINE COMPLETED!")
    print(f"📊 Final Aggregated Result: {final_result}")
    print(f"\n⏱️  DETAILED PERFORMANCE BREAKDOWN:")
    print(f"    - Reddit Fetching: {reddit_time:.2f}s")
    print(f"    - MarketAux Fetching: {marketaux_time:.2f}s")
    print(f"    - Price Fetching: {price_time:.2f}s")
    print(f"    - Reddit Analysis: {reddit_analysis_time:.2f}s")
    print(f"    - MarketAux Analysis: {marketaux_analysis_time:.2f}s")
    print(f"    - Price Forecasting: {forecast_time:.2f}s")
    print(f"    - Final Aggregation: {aggregation_time:.2f}s")
    print(f"    - Total Pipeline Time: {pipeline_end - pipeline_start:.2f}s")
    
    if output_csv_path:
        print("\n📈 METRICS SUMMARY:")
        print(rec.summary())
    
    print(f"\n🏗️  FULLY SEQUENTIAL ARCHITECTURE:")
    print(f"    ✅ One agent at a time execution")
    print(f"    ✅ Complete dependency chain")
    print(f"    ✅ Sequential coordination")
    print(f"    ✅ Predictable execution order")
    print(f"    ✅ No parallelization overhead")
    print(f"    ✅ Consistent metrics recording")
    print(f"    ⚠️  No parallelization benefits")
    print(f"    ⚠️  Longer total execution time")

if __name__ == "__main__":
    # Run with metrics recording
    run_fully_sequential_pipeline("TSLA", "results/fully_sequential_TSLA.csv") 