import time
import json
import ast
from celery import group
from app.utils.metrics import MetricsRecorder
from app.agents.reddit_fetcher import fetch_reddit_posts
from app.agents.marketaux_fetcher import fetch_marketaux_news
from app.agents.price_fetcher import fetch_price_data
from app.agents.semantic_analyzer import analyze_reddit_sentiment, analyze_marketaux_sentiment
from app.agents.price_forecaster import forecast_price
from app.agents.price_aggregator import aggregate_price

def run_pipeline_mixed(symbol: str, output_csv_path: str):
    rec = MetricsRecorder(label=f"mixed:{symbol}")
    rec.start()

    with rec.time_block("Fetchers (parallel)"):
        fetch_jobs = group(
            fetch_reddit_posts.s(symbol),
            fetch_marketaux_news.s(symbol),
            fetch_price_data.s(symbol)
        )()
        reddit_posts, marketaux_articles, prices = fetch_jobs.get()

    with rec.time_block("Analyzers+Forecaster (parallel)"):
        analysis_jobs = group(
            analyze_reddit_sentiment.s(reddit_posts),
            analyze_marketaux_sentiment.s(marketaux_articles),
            forecast_price.s(prices)
        )()
        reddit_result, marketaux_result, forecast_value = analysis_jobs.get()

        # Handle parsing results - they might already be parsed or need parsing
        try:
            if isinstance(reddit_result, str):
                reddit_result = ast.literal_eval(reddit_result)
            elif isinstance(reddit_result, dict) and "error" in reddit_result:
                print(f"Reddit analysis error: {reddit_result['error']}")
                reddit_result = []
        except (ValueError, SyntaxError) as e:
            print(f"Error parsing Reddit result: {e}")
            reddit_result = []

        try:
            if isinstance(marketaux_result, str):
                marketaux_result = ast.literal_eval(marketaux_result)
            elif isinstance(marketaux_result, dict) and "error" in marketaux_result:
                print(f"MarketAux analysis error: {marketaux_result['error']}")
                marketaux_result = []
        except (ValueError, SyntaxError) as e:
            print(f"Error parsing MarketAux result: {e}")
            marketaux_result = []

    with rec.time_block("Aggregator (sequential)"):
        final_result = aggregate_price.apply(
            args=(forecast_value, reddit_result, marketaux_result)
        ).get()

    rec.stop()
    rec.to_csv(output_csv_path)

    print(f"\n📈 Final Aggregated Result: {final_result}")
    print("\n⏱️ PERFORMANCE SUMMARY:")
    print(rec.summary())

if __name__ == "__main__":
    run_pipeline_mixed("TSLA", "results/mixed_TSLA.csv")