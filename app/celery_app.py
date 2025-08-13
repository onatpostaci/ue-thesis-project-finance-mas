from celery import Celery
import os

celery = Celery(
    "stock_insight_mas",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
)

celery.conf.task_routes = {
    # DECENTRALIZED FETCHERS GROUP - Shared queue for peer communication
    "app.agents.reddit_fetcher.fetch_reddit_posts": {"queue": "fetchers"},
    "app.agents.marketaux_fetcher.fetch_marketaux_news": {"queue": "fetchers"},
    "app.agents.price_fetcher.fetch_price_data": {"queue": "fetchers"},
    
    # Fetcher coordination tasks
    "app.agents.reddit_fetcher.coordinate_fetching": {"queue": "fetchers"},
    "app.agents.marketaux_fetcher.coordinate_fetching": {"queue": "fetchers"},
    "app.agents.price_fetcher.coordinate_fetching": {"queue": "fetchers"},

    # DECENTRALIZED ANALYZERS GROUP - Shared queue for peer communication
    "app.agents.semantic_analyzer.analyze_reddit_sentiment": {"queue": "analyzers"},
    "app.agents.semantic_analyzer.analyze_marketaux_sentiment": {"queue": "analyzers"},
    "app.agents.price_forecaster.forecast_price": {"queue": "analyzers"},
    
    # Analyzer coordination tasks
    "app.agents.semantic_analyzer.coordinate_analysis": {"queue": "analyzers"},
    "app.agents.price_forecaster.coordinate_analysis": {"queue": "analyzers"},

    # CENTRALIZED AGGREGATOR - Individual queue for final coordination
    "app.agents.price_aggregator.aggregate_price": {"queue": "aggregator"},
    "app.agents.price_aggregator.coordinate_final": {"queue": "aggregator"},
    
    # AUTONOMOUS CHAIN AGENTS - All use default queue for chain propagation
    "app.agents.reddit_fetcher_chain.fetch_reddit_posts_and_trigger": {"queue": "default"},
    "app.agents.marketaux_fetcher_chain.fetch_marketaux_news_and_trigger": {"queue": "default"},
    "app.agents.price_fetcher_chain.fetch_price_data_and_trigger": {"queue": "default"},
    "app.agents.semantic_analyzer_chain.analyze_reddit_sentiment_and_trigger": {"queue": "default"},
    "app.agents.price_forecaster_chain.forecast_price_and_trigger": {"queue": "default"},
    "app.agents.price_aggregator_chain.aggregate_price_and_complete": {"queue": "default"},
}

# Force Celery to import the modules where the tasks are defined
import app.agents.semantic_analyzer         # noqa: F401
import app.agents.marketaux_fetcher         # noqa: F401
import app.agents.reddit_fetcher            # noqa: F401
import app.agents.price_fetcher             # noqa: F401
import app.agents.price_forecaster          # noqa: F401
import app.agents.price_aggregator          # noqa: F401

# Import chain agents for autonomous chain architecture
import app.agents.reddit_fetcher_chain      # noqa: F401
import app.agents.marketaux_fetcher_chain   # noqa: F401
import app.agents.price_fetcher_chain       # noqa: F401
import app.agents.semantic_analyzer_chain   # noqa: F401
import app.agents.price_forecaster_chain    # noqa: F401
import app.agents.price_aggregator_chain    # noqa: F401
