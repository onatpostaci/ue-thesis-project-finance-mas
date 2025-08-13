#!/bin/bash

echo "🚀 Starting DECENTRALIZED MIXED-MODE Celery Workers..."
echo "   - Fetchers: Parallel execution with peer coordination"
echo "   - Analyzers: Parallel execution with peer coordination"
echo "   - Aggregator: Centralized final step"

# Kill any existing Celery workers
echo "🔄 Stopping existing workers..."
pkill -f 'celery.*worker' || true
sleep 2

# Start workers for decentralized mixed-mode architecture
echo "🔧 Starting workers..."

# Worker 1: Fetchers queue (Reddit, MarketAux, Price)
echo "   📡 Starting Fetchers Worker (Queue: fetchers)..."
celery -A app.celery_app worker --loglevel=info --queues=fetchers --concurrency=3 --hostname=fetcher_worker@%h &

# Worker 2: Analyzers queue (Sentiment Analysis, Price Forecasting)
echo "   🧠 Starting Analyzers Worker (Queue: analyzers)..."
celery -A app.celery_app worker --loglevel=info --queues=analyzers --concurrency=3 --hostname=analyzer_worker@%h &

# Worker 3: Aggregator queue (Final aggregation)
echo "   🔗 Starting Aggregator Worker (Queue: aggregator)..."
celery -A app.celery_app worker --loglevel=info --queues=aggregator --concurrency=1 --hostname=aggregator_worker@%h &

# Wait for workers to start
echo "⏳ Waiting for workers to start..."
sleep 5

# Check worker status
echo "📊 Worker Status:"
celery -A app.celery_app inspect active

echo ""
echo "✅ DECENTRALIZED MIXED-MODE Workers Started!"
echo "   - Fetchers: fetchers queue (parallel execution)"
echo "   - Analyzers: analyzers queue (parallel execution)"
echo "   - Aggregator: aggregator queue (sequential final step)"
echo ""
echo "🔧 To run the pipeline: python test_decentralized_mixed.py"
echo "📊 To monitor workers: celery -A app.celery_app inspect stats"
echo "🛑 To stop workers: pkill -f 'celery.*worker'" 