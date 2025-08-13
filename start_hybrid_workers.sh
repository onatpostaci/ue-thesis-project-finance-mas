#!/bin/bash

echo "🚀 Starting HYBRID Multi-Agent System Workers..."
echo "================================================"

echo ""
echo "📥 Starting DECENTRALIZED FETCHERS group (shared queue)..."
echo "   - Reddit Fetcher"
echo "   - MarketAux Fetcher" 
echo "   - Price Fetcher"
echo "   - All coordinate with each other automatically"
celery -A app.celery_app worker --loglevel=info --queues=fetchers --concurrency=3 &

echo ""
echo "🔍 Starting DECENTRALIZED ANALYZERS group (shared queue)..."
echo "   - Reddit Sentiment Analyzer"
echo "   - MarketAux Sentiment Analyzer"
echo "   - Price Forecaster"
echo "   - All coordinate with each other automatically"
celery -A app.celery_app worker --loglevel=info --queues=analyzers --concurrency=3 &

echo ""
echo "🎯 Starting CENTRALIZED AGGREGATOR (individual queue)..."
echo "   - Price Aggregator"
echo "   - Final coordination and decision making"
celery -A app.celery_app worker --loglevel=info --queues=aggregator --concurrency=1 &

echo ""
echo "✅ All workers started!"
echo ""
echo "🏗️  ARCHITECTURE:"
echo "   - Fetchers: DECENTRALIZED (peer-to-peer coordination)"
echo "   - Analyzers: DECENTRALIZED (peer-to-peer coordination)"
echo "   - Aggregator: CENTRALIZED (final coordination)"
echo ""
echo "📊 Monitor workers with: celery -A app.celery_app inspect active"
echo "🛑 Stop all workers with: pkill -f 'celery.*worker'"
echo ""
echo "🧪 Test with: python test_hybrid_decentralized.py"