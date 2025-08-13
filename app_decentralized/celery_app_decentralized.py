from celery import Celery
import os

celery = Celery(
    "stock_insight_decentralized",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
)

# DECENTRALIZED ARCHITECTURE - All agents share queues for peer-to-peer communication
celery.conf.task_routes = {
    # SHARED FETCHERS QUEUE - All fetchers coordinate with each other
    "app_decentralized.agents.reddit_fetcher_decentralized.fetch_reddit_posts": {"queue": "shared_fetchers"},
    "app_decentralized.agents.marketaux_fetcher_decentralized.fetch_marketaux_news": {"queue": "shared_fetchers"},
    "app_decentralized.agents.price_fetcher_decentralized.fetch_price_data": {"queue": "shared_fetchers"},
    
    # Fetcher coordination and discovery tasks
    "app_decentralized.agents.reddit_fetcher_decentralized.discover_peers": {"queue": "shared_fetchers"},
    "app_decentralized.agents.marketaux_fetcher_decentralized.discover_peers": {"queue": "shared_fetchers"},
    "app_decentralized.agents.price_fetcher_decentralized.discover_peers": {"queue": "shared_fetchers"},
    "app_decentralized.agents.reddit_fetcher_decentralized.coordinate_with_peers": {"queue": "shared_fetchers"},
    "app_decentralized.agents.marketaux_fetcher_decentralized.coordinate_with_peers": {"queue": "shared_fetchers"},
    "app_decentralized.agents.price_fetcher_decentralized.coordinate_with_peers": {"queue": "shared_fetchers"},

    # SHARED ANALYZERS QUEUE - All analyzers coordinate with each other
    "app_decentralized.agents.semantic_analyzer_decentralized.analyze_reddit_sentiment": {"queue": "shared_analyzers"},
    "app_decentralized.agents.semantic_analyzer_decentralized.analyze_marketaux_sentiment": {"queue": "shared_analyzers"},
    "app_decentralized.agents.price_forecaster_decentralized.forecast_price": {"queue": "shared_analyzers"},
    
    # Analyzer coordination and collaboration tasks
    "app_decentralized.agents.semantic_analyzer_decentralized.collaborate_with_peers": {"queue": "shared_analyzers"},
    "app_decentralized.agents.price_forecaster_decentralized.collaborate_with_peers": {"queue": "shared_analyzers"},
    "app_decentralized.agents.semantic_analyzer_decentralized.share_insights": {"queue": "shared_analyzers"},
    "app_decentralized.agents.price_forecaster_decentralized.share_insights": {"queue": "shared_analyzers"},

    # SHARED COORDINATION QUEUE - Cross-group communication and final aggregation
    "app_decentralized.agents.coordinator_decentralized.coordinate_groups": {"queue": "shared_coordination"},
    "app_decentralized.agents.coordinator_decentralized.aggregate_results": {"queue": "shared_coordination"},
    "app_decentralized.agents.coordinator_decentralized.finalize_pipeline": {"queue": "shared_coordination"},
}

# Force Celery to import the modules where the tasks are defined
import app_decentralized.agents.reddit_fetcher_decentralized         # noqa: F401
import app_decentralized.agents.marketaux_fetcher_decentralized     # noqa: F401
import app_decentralized.agents.price_fetcher_decentralized         # noqa: F401
import app_decentralized.agents.semantic_analyzer_decentralized     # noqa: F401
import app_decentralized.agents.price_forecaster_decentralized      # noqa: F401
import app_decentralized.agents.coordinator_decentralized           # noqa: F401 